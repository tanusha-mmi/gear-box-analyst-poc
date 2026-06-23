import json
import sys
from pathlib import Path
from typing import Any

root = Path(__file__).parent
active = root / "active"
search_dir = active if active.is_dir() and any(active.glob("*.json")) else root
if len(sys.argv) > 1:
    search_dir = Path(sys.argv[1])
files = {
    p.stem: json.loads(p.read_text(encoding="utf-8"))
    for p in search_dir.glob("*.json")
    if p.name not in ("manifest.json",)
}

issues, warnings, missing = [], [], []
SENSORS = [f"AN{i}" for i in range(3, 11)]


def nested_get(obj: Any, *keys: str, default: Any = None) -> Any:
    cur = obj
    for key in keys:
        if not isinstance(cur, dict) or key not in cur:
            return default
        cur = cur[key]
    return cur


def require_file(stem: str) -> dict[str, Any] | None:
    data = files.get(stem)
    if not isinstance(data, dict):
        missing.append(f"{stem}.json: missing or not an object")
        return None
    return data


kinematics = require_file("gearbox_kinematics")
structure = require_file("gearbox_structure")
registry = require_file("component_registry")
frequency_reference = require_file("frequency_reference")
damage_history = require_file("gearbox_damage_history")
gear_failures = require_file("gear_failures")
hypothesis_rules = require_file("hypothesis_rules")
sensor_locations = require_file("sensor_locations")
baselines = require_file("baselines")

if kinematics and structure and registry:
    mappings = {
        "kinematics": kinematics.get("sensor_to_stage_mapping") or {},
        "structure": structure.get("sensor_to_stage_mapping") or {},
        "registry": {
            k: v.get("stage_primary")
            for k, v in (registry.get("sensor_registry") or {}).items()
            if isinstance(v, dict)
        },
    }
    for sensor in SENSORS:
        vals = {name: mapping.get(sensor) for name, mapping in mappings.items()}
        present = {name: value for name, value in vals.items() if value is not None}
        if len(present) >= 2 and len(set(present.values())) > 1:
            message = f"Sensor {sensor} stage mismatch: {vals}"
            if len(present) == len(mappings):
                issues.append(message)
            else:
                warnings.append(f"{message} (incomplete cross-file mappings)")
        elif 0 < len(present) < len(mappings):
            missing.append(f"Sensor {sensor}: incomplete stage mapping across knowledge files")

if kinematics:
    gt = kinematics.get("gear_train") or {}
    stage_ratios = {
        stage: nested_get(gt, stage, "ratio")
        for stage in ("planetary_stage", "intermediate_stage", "high_speed_stage")
    }
    if all(ratio is not None for ratio in stage_ratios.values()):
        r = stage_ratios["planetary_stage"] * stage_ratios["intermediate_stage"] * stage_ratios["high_speed_stage"]
        overall = kinematics.get("overall_ratio")
        if overall is None:
            missing.append("gearbox_kinematics.overall_ratio: not set")
        else:
            expected_ratio = float(overall)
            ratio_tol = max(0.06, expected_ratio * 0.001)
            if abs(r - expected_ratio) > ratio_tol:
                issues.append(f"Overall ratio product {r:.4f} != {expected_ratio}")
    elif gt:
        missing.append(
            "gearbox_kinematics.gear_train: incomplete stage ratios "
            f"({', '.join(stage for stage, ratio in stage_ratios.items() if ratio is None)} missing)"
        )
    else:
        missing.append("gearbox_kinematics.gear_train: not populated")

if kinematics and frequency_reference:
    dk = kinematics.get("derived_kinematics") or {}
    fr = frequency_reference.get("gear_mesh_frequencies") or {}
    gmf_checks = [
        (
            "planetary",
            nested_get(dk, "planetary_stage", "planet_to_ring_gmf_hz"),
            nested_get(fr, "planet_to_ring", "hz_at_1800"),
        ),
        (
            "ims",
            nested_get(dk, "intermediate_stage", "gmf_hz"),
            nested_get(fr, "sun_shaft_to_intermediate", "hz_at_1800"),
        ),
        (
            "hss",
            nested_get(dk, "high_speed_stage", "gmf_hz"),
            nested_get(fr, "intermediate_to_hss", "hz_at_1800"),
        ),
    ]
    for label, kinematics_hz, reference_hz in gmf_checks:
        if kinematics_hz is None or reference_hz is None:
            if kinematics_hz is not None or reference_hz is not None:
                missing.append(f"GMF {label}: incomplete kinematics/frequency_reference pair")
            continue
        if abs(kinematics_hz - reference_hz) > 0.01:
            issues.append(f"GMF {label} mismatch kinematics={kinematics_hz} freq_ref={reference_hz}")

BEARING_IDS = {
    "PLC-A", "PLC-B", "PL-A", "PL-B",
    "LS-SH-A", "LS-SH-B", "LS-SH-C",
    "IMS-SH-A", "IMS-SH-B", "IMS-SH-C",
    "HS-SH-A", "HS-SH-B", "HS-SH-C",
}
if frequency_reference:
    freq_bearings = frequency_reference.get("bearing_defect_frequencies") or {}
    if freq_bearings:
        for bid in BEARING_IDS:
            if bid not in freq_bearings:
                missing.append(f"Bearing {bid} not in frequency_reference")
        for bid, entry in freq_bearings.items():
            if not isinstance(entry, dict) or entry.get("inherits"):
                continue
            if "hz_at_1800" not in entry:
                missing.append(f"frequency_reference {bid}: missing hz_at_1800")
            if "hz_at_1200" not in entry:
                missing.append(f"frequency_reference {bid}: missing hz_at_1200")
    else:
        missing.append("frequency_reference.bearing_defect_frequencies: not populated")

if registry and damage_history:
    reg_damage = registry.get("damage_locations") or {}
    hist_rows = damage_history.get("nrel_table_5_damage") or []
    hist = {
        row["damage_location_id"]: row
        for row in hist_rows
        if isinstance(row, dict) and row.get("damage_location_id")
    }
    if reg_damage:
        for did, entry in reg_damage.items():
            if did not in hist:
                issues.append(f"{did} in registry but not damage_history")
            elif isinstance(entry, dict):
                reg_f = set(entry.get("verified_failures") or [])
                if not reg_f:
                    missing.append(f"{did}: registry verified_failures not populated")
                    continue
                hist_f = set(
                    x.lower().replace(" ", "_")
                    for x in (hist[did].get("failure_modes") or [])
                )
                if reg_f != hist_f:
                    issues.append(f"{did} failure mismatch registry={reg_f} history={hist_f}")
    elif hist:
        missing.append("component_registry.damage_locations: not populated")

if gear_failures and registry:
    gf = gear_failures.get("failure_modes") or {}
    reg_damage = registry.get("damage_locations") or {}
    for fm in gf.values():
        if not isinstance(fm, dict):
            continue
        for loc in fm.get("damage_locations") or []:
            if loc not in reg_damage:
                issues.append(f"gear_failures references unknown damage location {loc}")

if baselines:
    def walk_nulls(o: Any, counts: list[int] | None = None) -> list[int]:
        counts = counts or [0, 0]
        if isinstance(o, dict):
            for value in o.values():
                walk_nulls(value, counts)
        elif o is None:
            counts[0] += 1
        elif isinstance(o, (str, int, float, bool)):
            counts[1] += 1
        return counts

    n_null, _ = walk_nulls(baselines.get("sensors"))
    missing.append(f"baselines.json: {n_null} null values in sensor metrics (pending healthy .mat)")

if hypothesis_rules and gear_failures:
    gf = gear_failures.get("failure_modes") or {}
    gf_ids = set(gf.keys())

    def failure_mode_known(failure: str) -> bool:
        if not failure:
            return True
        if failure in gf_ids:
            return True
        normalized = failure.lower().replace(" ", "_")
        if normalized in gf_ids:
            return True
        for fm in gf.values():
            if isinstance(fm, dict) and str(fm.get("name", "")).lower() == failure.lower():
                return True
        return False

    for rule in hypothesis_rules.get("hypothesis_rules") or []:
        if not isinstance(rule, dict):
            continue
        fm = rule.get("failure_mode")
        for failure in (fm if isinstance(fm, list) else [fm]):
            if failure and not failure_mode_known(str(failure)):
                warnings.append(
                    f"hypothesis {rule.get('id')} references failure_mode not in gear_failures: {failure}"
                )

if sensor_locations:
    relationships = sensor_locations.get("sensor_relationships") or {}
    if "low_speed_stage" in relationships:
        warnings.append("sensor_locations group key low_speed_stage != stage id low_speed_shaft")
    power_flow = nested_get(sensor_locations, "stage_hierarchy", "power_flow", default=[])
    if isinstance(power_flow, list) and "Low-Speed Shaft" not in power_flow:
        warnings.append("sensor_locations power_flow omits Low-Speed Shaft")
    an5 = nested_get(sensor_locations, "sensors", "AN5")
    if isinstance(an5, dict) and an5.get("monitoring_region") == "LS_ST":
        warnings.append("AN5 monitoring_region LS_ST should be LS_SH")

print("=== ERRORS ===")
for item in issues:
    print(item)
print("=== WARNINGS ===")
for item in warnings:
    print(item)
print("=== MISSING ===")
for item in missing:
    print(item)
print(f"\nTotals: {len(issues)} errors, {len(warnings)} warnings, {len(missing)} missing")
if issues:
    sys.exit(1)

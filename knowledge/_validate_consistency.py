import json
import sys
from pathlib import Path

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

mappings = {
    "kinematics": files["gearbox_kinematics"]["sensor_to_stage_mapping"],
    "structure": files["gearbox_structure"]["sensor_to_stage_mapping"],
    "registry": {k: v["stage_primary"] for k, v in files["component_registry"]["sensor_registry"].items()},
}
for s in SENSORS:
    vals = {m: mappings[m].get(s) for m in mappings}
    if len(set(vals.values())) > 1:
        issues.append(f"Sensor {s} stage mismatch: {vals}")

gt = files["gearbox_kinematics"]["gear_train"]
r = gt["planetary_stage"]["ratio"] * gt["intermediate_stage"]["ratio"] * gt["high_speed_stage"]["ratio"]
expected_ratio = float(files["gearbox_kinematics"].get("overall_ratio", 81.49))
# Stage ratios are rounded (5.71 x 3.57 x 4.0 = 81.5388); allow small drift vs catalog overall_ratio
ratio_tol = max(0.06, expected_ratio * 0.001)
if abs(r - expected_ratio) > ratio_tol:
    issues.append(f"Overall ratio product {r:.4f} != {expected_ratio}")

dk = files["gearbox_kinematics"]["derived_kinematics"]
fr = files["frequency_reference"]["gear_mesh_frequencies"]
for label, a, b in [
    ("planetary", dk["planetary_stage"]["planet_to_ring_gmf_hz"], fr["planet_to_ring"]["hz_at_1800"]),
    ("ims", dk["intermediate_stage"]["gmf_hz"], fr["sun_shaft_to_intermediate"]["hz_at_1800"]),
    ("hss", dk["high_speed_stage"]["gmf_hz"], fr["intermediate_to_hss"]["hz_at_1800"]),
]:
    if abs(a - b) > 0.01:
        issues.append(f"GMF {label} mismatch kinematics={a} freq_ref={b}")

BEARING_IDS = {
    "PLC-A", "PLC-B", "PL-A", "PL-B",
    "LS-SH-A", "LS-SH-B", "LS-SH-C",
    "IMS-SH-A", "IMS-SH-B", "IMS-SH-C",
    "HS-SH-A", "HS-SH-B", "HS-SH-C",
}
freq_bearings = set(files["frequency_reference"]["bearing_defect_frequencies"])
for bid in BEARING_IDS:
    if bid not in freq_bearings:
        issues.append(f"Bearing {bid} not in frequency_reference")

for bid, entry in files["frequency_reference"]["bearing_defect_frequencies"].items():
    if entry.get("inherits"):
        continue
    if "hz_at_1800" not in entry:
        missing.append(f"frequency_reference {bid}: missing hz_at_1800")
    if "hz_at_1200" not in entry:
        missing.append(f"frequency_reference {bid}: missing hz_at_1200")

reg_damage = files["component_registry"]["damage_locations"]
hist = {d["damage_location_id"]: d for d in files["gearbox_damage_history"]["nrel_table_5_damage"]}
for did, d in reg_damage.items():
    if did not in hist:
        issues.append(f"{did} in registry but not damage_history")
    else:
        reg_f = set(d["verified_failures"])
        hist_f = set(x.lower().replace(" ", "_") for x in hist[did]["failure_modes"])
        if reg_f != hist_f:
            issues.append(f"{did} failure mismatch registry={reg_f} history={hist_f}")

gf = files["gear_failures"]["failure_modes"]
gf_ids = set(gf.keys())
for fm in gf.values():
    for loc in fm.get("damage_locations", []):
        if loc not in reg_damage:
            issues.append(f"gear_failures references unknown damage location {loc}")

nulls = [1 for _ in [None]]  # placeholder
def walk_nulls(o, counts=None):
    counts = counts or [0, 0]
    if isinstance(o, dict):
        for v in o.values():
            walk_nulls(v, counts)
    elif o is None:
        counts[0] += 1
    elif isinstance(o, (str, int, float, bool)):
        counts[1] += 1
    return counts
n_null, n_total = walk_nulls(files["baselines"]["sensors"])
missing.append(f"baselines.json: {n_null} null values in sensor metrics (pending healthy .mat)")

for rule in files["hypothesis_rules"]["hypothesis_rules"]:
    fm = rule["failure_mode"]
    for f in (fm if isinstance(fm, list) else [fm]):
        if f not in gf_ids:
            issues.append(f"hypothesis {rule['id']} unknown failure_mode {f}")

sl = files["sensor_locations"]
if "low_speed_stage" in sl["sensor_relationships"]:
    warnings.append("sensor_locations group key low_speed_stage != stage id low_speed_shaft")
if "Low-Speed Shaft" not in sl["stage_hierarchy"]["power_flow"]:
    warnings.append("sensor_locations power_flow omits Low-Speed Shaft")
if sl["sensors"]["AN5"]["monitoring_region"] == "LS_ST":
    warnings.append("AN5 monitoring_region LS_ST should be LS_SH")

print("=== ERRORS ===")
for i in issues:
    print(i)
print("=== WARNINGS ===")
for w in warnings:
    print(w)
print("=== MISSING ===")
for m in missing:
    print(m)
print(f"\nTotals: {len(issues)} errors, {len(warnings)} warnings")
if issues:
    sys.exit(1)

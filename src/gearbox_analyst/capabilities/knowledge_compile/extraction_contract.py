"""Canonical compile extraction contract — IDs, shapes, validate, normalize."""

from __future__ import annotations

from copy import deepcopy
from typing import Any

SENSOR_IDS = frozenset(f"AN{i}" for i in range(3, 11))

STAGE_IDS = frozenset(
    {
        "planetary_stage",
        "low_speed_shaft",
        "intermediate_stage",
        "high_speed_stage",
    }
)

GEAR_TRAIN_STAGES = (
    "planetary_stage",
    "intermediate_stage",
    "high_speed_stage",
)

BEARING_IDS = frozenset(
    {
        "PLC-A",
        "PLC-B",
        "PL-A",
        "PL-B",
        "LS-SH-A",
        "LS-SH-B",
        "LS-SH-C",
        "IMS-SH-A",
        "IMS-SH-B",
        "IMS-SH-C",
        "HS-SH-A",
        "HS-SH-B",
        "HS-SH-C",
    }
)

STAGE_ID_ALIASES: dict[str, str] = {
    "low_speed_stage": "low_speed_shaft",
    "ls_stage": "low_speed_shaft",
    "ls_shaft": "low_speed_shaft",
    "planetary": "planetary_stage",
    "intermediate": "intermediate_stage",
    "ims_stage": "intermediate_stage",
    "high_speed": "high_speed_stage",
    "hss_stage": "high_speed_stage",
}

BEARING_KEY_ALIASES: dict[str, str] = {
    "HSS_A1": "HS-SH-A",
    "HSS_A2": "HS-SH-B",
    "HSS_B": "HS-SH-C",
    "HSS-A1": "HS-SH-A",
    "HSS-A2": "HS-SH-B",
    "HSS-B": "HS-SH-C",
    "IMS_A": "IMS-SH-A",
    "IMS_B": "IMS-SH-B",
    "IMS_C": "IMS-SH-C",
    "PLC_A": "PLC-A",
    "PLC_B": "PLC-B",
}

HZ_AT_KEYS = ("hz_at_1800", "hz_at_1200")

CANONICAL_FORMAT_RULES = """
STRICT FORMAT RULES (violations cause rejection and retry):
- Stage IDs ONLY: planetary_stage, low_speed_shaft, intermediate_stage, high_speed_stage
  (never low_speed_stage, stage_ls, stage_ims, stage_hss)
- Sensor IDs ONLY: AN3, AN4, AN5, AN6, AN7, AN8, AN9, AN10
- Bearing catalog IDs ONLY (14 total): PLC-A, PLC-B, PL-A, PL-B, LS-SH-A, LS-SH-B, LS-SH-C,
  IMS-SH-A, IMS-SH-B, IMS-SH-C, HS-SH-A, HS-SH-B, HS-SH-C
- gear_train MUST include planetary_stage, intermediate_stage, high_speed_stage each with numeric "ratio"
  OR omit gear_train entirely — never send gear_train: {}
- bearing_defect_frequencies entries MUST use catalog IDs as keys with:
    "hz_at_1800": { "outer_race_bpfo": <float>, "inner_race_bpfi": <float>, "cage_ftf": <float>, ... },
    "hz_at_1200": { same keys scaled for 1200 rpm HSS }
  Never use HSS_A1, outer_race_hz_1800rpm, or flat frequency field names.
- gear_mesh_frequencies keys: planet_to_ring, sun_shaft_to_intermediate, intermediate_to_hss
  each with hz_at_1800 and hz_at_1200 (numeric).
"""


def _normalize_stage_id(value: Any) -> Any:
    if not isinstance(value, str):
        return value
    key = value.strip()
    return STAGE_ID_ALIASES.get(key, key)


def _normalize_bearing_key(key: str) -> str:
    stripped = key.strip()
    if stripped in BEARING_IDS:
        return stripped
    return BEARING_KEY_ALIASES.get(stripped, stripped)


def _is_empty_mapping(value: Any) -> bool:
    return isinstance(value, dict) and len(value) == 0


def _normalize_stage_mapping(mapping: dict[str, Any]) -> dict[str, Any]:
    return {sensor: _normalize_stage_id(stage) for sensor, stage in mapping.items()}


def _normalize_bearing_frequencies(bearings: dict[str, Any]) -> dict[str, Any]:
    normalized: dict[str, Any] = {}
    for key, entry in bearings.items():
        if not isinstance(key, str):
            continue
        canon = _normalize_bearing_key(key)
        if _is_empty_mapping(entry):
            continue
        normalized[canon] = entry
    return normalized


def _prune_empty_dicts(obj: Any) -> Any:
    if not isinstance(obj, dict):
        return obj
    pruned: dict[str, Any] = {}
    for key, value in obj.items():
        if _is_empty_mapping(value):
            continue
        if isinstance(value, dict):
            nested = _prune_empty_dicts(value)
            if isinstance(nested, dict) and not nested:
                continue
            pruned[key] = nested
        else:
            pruned[key] = value
    return pruned


def normalize_extraction(extraction: dict[str, Any]) -> dict[str, Any]:
    """Map common LLM aliases and drop empty {} merges before patching."""
    data = deepcopy(extraction)

    kin = data.get("gearbox_kinematics_additions")
    if isinstance(kin, dict):
        if "sensor_to_stage_mapping" in kin:
            kin["sensor_to_stage_mapping"] = _normalize_stage_mapping(kin["sensor_to_stage_mapping"])
        data["gearbox_kinematics_additions"] = _prune_empty_dicts(kin)

    structure = data.get("gearbox_structure_additions")
    if isinstance(structure, dict) and "sensor_to_stage_mapping" in structure:
        structure["sensor_to_stage_mapping"] = _normalize_stage_mapping(structure["sensor_to_stage_mapping"])
        data["gearbox_structure_additions"] = _prune_empty_dicts(structure)

    registry = data.get("component_registry_additions")
    if isinstance(registry, dict):
        sensors = registry.get("sensor_registry")
        if isinstance(sensors, dict):
            for entry in sensors.values():
                if isinstance(entry, dict) and "stage_primary" in entry:
                    entry["stage_primary"] = _normalize_stage_id(entry["stage_primary"])
        data["component_registry_additions"] = _prune_empty_dicts(registry)

    sl = data.get("sensor_locations_additions")
    if isinstance(sl, dict):
        rel = sl.get("sensor_relationships")
        if isinstance(rel, dict):
            sl["sensor_relationships"] = {
                _normalize_stage_id(k) if isinstance(k, str) else k: v for k, v in rel.items()
            }
        data["sensor_locations_additions"] = _prune_empty_dicts(sl)

    freq = data.get("frequency_reference_additions")
    if isinstance(freq, dict):
        bearings = freq.get("bearing_defect_frequencies")
        if isinstance(bearings, dict):
            freq["bearing_defect_frequencies"] = _normalize_bearing_frequencies(bearings)
        data["frequency_reference_additions"] = _prune_empty_dicts(freq)

    for additions_key in list(data.keys()):
        if additions_key.endswith("_additions") and isinstance(data[additions_key], dict):
            data[additions_key] = _prune_empty_dicts(data[additions_key])

    return data


def _validate_stage_mapping(path: str, mapping: dict[str, Any], errors: list[str]) -> None:
    for sensor, stage in mapping.items():
        if sensor not in SENSOR_IDS:
            errors.append(f"{path}: unknown sensor '{sensor}' (use AN3–AN10)")
        if isinstance(stage, str) and stage not in STAGE_IDS:
            errors.append(
                f"{path}.{sensor}: invalid stage '{stage}' — use one of {sorted(STAGE_IDS)}"
            )


def _validate_bearing_entry(bid: str, entry: dict[str, Any], errors: list[str]) -> None:
    if entry.get("inherits"):
        return
    for hz_key in HZ_AT_KEYS:
        if hz_key not in entry:
            errors.append(f"bearing_defect_frequencies.{bid}: missing '{hz_key}' object")
            continue
        band = entry[hz_key]
        if not isinstance(band, dict) or not band:
            errors.append(f"bearing_defect_frequencies.{bid}.{hz_key}: must be a non-empty object")


def validate_extraction(extraction: dict[str, Any]) -> list[str]:
    """Return human-readable validation errors; empty list means acceptable."""
    errors: list[str] = []

    kin = extraction.get("gearbox_kinematics_additions") or {}
    if isinstance(kin, dict):
        if "gear_train" in kin:
            gt = kin["gear_train"]
            if not isinstance(gt, dict) or not gt:
                errors.append(
                    "gearbox_kinematics_additions.gear_train is empty — populate all three stages "
                    f"({', '.join(GEAR_TRAIN_STAGES)}) with ratio or omit gear_train"
                )
            else:
                for stage in GEAR_TRAIN_STAGES:
                    stage_entry = gt.get(stage)
                    if not isinstance(stage_entry, dict) or stage_entry.get("ratio") is None:
                        errors.append(f"gear_train.{stage}.ratio is required (numeric)")

        mapping = kin.get("sensor_to_stage_mapping") or {}
        if mapping:
            _validate_stage_mapping("gearbox_kinematics_additions.sensor_to_stage_mapping", mapping, errors)

    structure = extraction.get("gearbox_structure_additions") or {}
    if isinstance(structure, dict):
        mapping = structure.get("sensor_to_stage_mapping") or {}
        if mapping:
            _validate_stage_mapping("gearbox_structure_additions.sensor_to_stage_mapping", mapping, errors)

    registry = extraction.get("component_registry_additions") or {}
    if isinstance(registry, dict):
        sensors = registry.get("sensor_registry") or {}
        for sensor, entry in sensors.items():
            if sensor not in SENSOR_IDS:
                errors.append(f"component_registry sensor_registry: unknown sensor '{sensor}'")
            if isinstance(entry, dict):
                stage = entry.get("stage_primary")
                if isinstance(stage, str) and stage not in STAGE_IDS:
                    errors.append(
                        f"component_registry.{sensor}.stage_primary: invalid '{stage}'"
                    )

    sl = extraction.get("sensor_locations_additions") or {}
    if isinstance(sl, dict):
        rel = sl.get("sensor_relationships") or {}
        for stage_key in rel:
            if isinstance(stage_key, str) and stage_key not in STAGE_IDS:
                errors.append(
                    f"sensor_locations.sensor_relationships: invalid key '{stage_key}'"
                )

    freq = extraction.get("frequency_reference_additions") or {}
    if isinstance(freq, dict):
        bearings = freq.get("bearing_defect_frequencies") or {}
        if bearings:
            for bid, entry in bearings.items():
                if bid not in BEARING_IDS:
                    errors.append(
                        f"bearing_defect_frequencies: invalid key '{bid}' — "
                        f"use catalog IDs {sorted(BEARING_IDS)}"
                    )
                elif isinstance(entry, dict):
                    _validate_bearing_entry(bid, entry, errors)
                else:
                    errors.append(f"bearing_defect_frequencies.{bid}: must be an object")

        gmf = freq.get("gear_mesh_frequencies") or {}
        if gmf:
            for mesh_key, entry in gmf.items():
                if not isinstance(entry, dict):
                    continue
                for hz_key in HZ_AT_KEYS:
                    if hz_key not in entry:
                        errors.append(f"gear_mesh_frequencies.{mesh_key}: missing {hz_key}")
                hz_1800 = entry.get("hz_at_1800")
                if mesh_key == "sun_shaft_to_intermediate" and isinstance(hz_1800, (int, float)):
                    if hz_1800 < 50:
                        errors.append(
                            "gear_mesh_frequencies.sun_shaft_to_intermediate.hz_at_1800 "
                            f"is {hz_1800} — that is intermediate shaft speed, not GMF; "
                            "use 172.5 Hz at 1800 rpm HSS (NREL Table 3.1)"
                        )

    return errors


def format_retry_feedback(errors: list[str]) -> str:
    return (
        "PREVIOUS EXTRACTION REJECTED — fix these issues and return corrected JSON only:\n"
        + "\n".join(f"- {err}" for err in errors)
        + "\n\n"
        + CANONICAL_FORMAT_RULES
    )

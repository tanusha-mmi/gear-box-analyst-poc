"""Empty scaffolds and patch helpers for asset knowledge JSON files."""

from __future__ import annotations

from typing import Any

from src.gearbox_analyst.capabilities.knowledge_compile.proposal import ProposalPatch

# LLM extraction key -> target knowledge file (all except baselines.json)
ASSET_COMPILE_TARGETS: dict[str, str] = {
    "component_registry_additions": "component_registry.json",
    "sensor_locations_additions": "sensor_locations.json",
    "gearbox_kinematics_additions": "gearbox_kinematics.json",
    "gearbox_structure_additions": "gearbox_structure.json",
    "bearing_catalog_additions": "bearing_catalog.json",
    "damage_history_additions": "gearbox_damage_history.json",
    "data_loader_metadata_additions": "data_loader_metadata.json",
    "frequency_reference_additions": "frequency_reference.json",
    "analysis_tool_catalog_additions": "analysis_tool_catalog.json",
}

ASSET_EXTRACTION_SCHEMA = """
  "component_registry_additions": {
    "gearbox_name": "string",
    "overall_ratio": 81.49,
    "stages": { "stage_id": { "name": "", "sensors_primary": ["AN3"] } },
    "sensor_registry": { "AN3": { "stage_primary": "planetary_stage", "component": "" } },
    "damage_locations": { "damage_1": { "component_id": "", "verified_failures": [] } },
    "power_flow": []
  },
  "sensor_locations_additions": {
    "sensors": { "AN3": { "location": "", "monitoring_region": "", "direction": "radial|axial" } },
    "sensor_relationships": { "planetary_stage": ["AN3", "AN4"] },
    "stage_hierarchy": {}
  },
  "gearbox_kinematics_additions": {
    "operating_conditions": {},
    "gear_train": {},
    "sensor_to_stage_mapping": { "AN3": "planetary_stage" },
    "derived_kinematics": {},
    "reasoning_priority": {}
  },
  "gearbox_structure_additions": {
    "stages": {},
    "sensor_to_stage_mapping": {},
    "reasoning_rules": {},
    "external_knowledge_files": []
  },
  "bearing_catalog_additions": {
    "planet_carrier": { "PLC-A": { "type": "", "monitored_by_sensors": ["AN10"] } },
    "high_speed_shaft": {}
  },
  "damage_history_additions": {
    "damage_assessment": {},
    "nrel_table_5_damage": [
      { "damage_number": 1, "component": "", "failure_modes": [], "damage_location_id": "damage_1" }
    ],
    "reasoning_guidance": {}
  },
  "data_loader_metadata_additions": {
    "sample_rate_hz": 40000,
    "sensor_variable_names": ["AN3", "AN4", "AN5", "AN6", "AN7", "AN8", "AN9", "AN10"],
    "operating_condition": {},
    "healthy_files": {},
    "damaged_files": {}
  },
  "frequency_reference_additions": {
    "operating_points": {},
    "shaft_frequencies": {},
    "gear_mesh_frequencies": {},
    "bearing_defect_frequencies": {},
    "envelope_bands_hz": []
  },
  "analysis_tool_catalog_additions": {
    "tools": { "rms": { "id": "rms", "name": "", "domain": "time_domain" } },
    "screening_sequence": [],
    "deep_dive_triggers": {}
  },
"""


def empty_component_registry() -> dict[str, Any]:
    return {
        "gearbox_name": "",
        "overall_ratio": None,
        "source": "",
        "planetary_configuration": {},
        "power_flow": [],
        "stages": {},
        "sensor_registry": {},
        "damage_locations": {},
    }


def empty_sensor_locations() -> dict[str, Any]:
    return {
        "gearbox_name": "",
        "overall_ratio": None,
        "sensor_relationships": {},
        "stage_hierarchy": {"power_flow": [], "components": {}},
        "sensors": {},
    }


def empty_gearbox_kinematics() -> dict[str, Any]:
    return {
        "gearbox_name": "",
        "gearbox_type": "",
        "overall_ratio": None,
        "operating_conditions": {},
        "planetary_configuration": {},
        "power_flow": [],
        "stages": {},
        "gear_train": {},
        "sensor_to_stage_mapping": {},
        "derived_kinematics": {},
        "reasoning_priority": {},
    }


def empty_gearbox_structure() -> dict[str, Any]:
    return {
        "gearbox_name": "",
        "overall_ratio": None,
        "gearbox_type": "",
        "source": "",
        "power_flow": [],
        "stages": {},
        "sensor_to_stage_mapping": {},
        "reasoning_rules": {},
        "external_knowledge_files": [],
    }


def empty_bearing_catalog() -> dict[str, Any]:
    return {
        "source": "",
        "frequency_reference": "frequency_reference.json",
        "planet_carrier": {},
        "planet": {},
        "low_speed_shaft": {},
        "intermediate_shaft": {},
        "high_speed_shaft": {},
    }


def empty_damage_history() -> dict[str, Any]:
    return {
        "asset": "",
        "damage_assessment": {},
        "nrel_table_5_damage": [],
        "reasoning_guidance": {},
    }


def empty_data_loader_metadata() -> dict[str, Any]:
    return {
        "source": "",
        "file_format": "matlab_v7_mat",
        "sample_rate_hz": None,
        "units": "m/s^2",
        "duration_seconds_per_file": 60,
        "sensor_variable_names": [],
        "healthy_files": {},
        "damaged_files": {},
        "operating_condition": {},
        "condition_detection": {},
    }


def empty_frequency_reference() -> dict[str, Any]:
    return {
        "source": "",
        "benchmark_dataset": "",
        "confidence": "",
        "operating_points": {},
        "shaft_frequencies": {},
        "gear_mesh_frequencies": {},
        "bearing_defect_frequencies": {},
        "envelope_bands_hz": [],
    }


def empty_analysis_tool_catalog() -> dict[str, Any]:
    return {
        "version": "1.0",
        "sampling_frequency_hz": None,
        "default_operating_point": "op_1800",
        "tools": {},
        "screening_sequence": [],
        "deep_dive_triggers": {},
    }


EMPTY_ASSET_BUILDERS: dict[str, Any] = {
    "component_registry.json": empty_component_registry,
    "sensor_locations.json": empty_sensor_locations,
    "gearbox_kinematics.json": empty_gearbox_kinematics,
    "gearbox_structure.json": empty_gearbox_structure,
    "bearing_catalog.json": empty_bearing_catalog,
    "gearbox_damage_history.json": empty_damage_history,
    "data_loader_metadata.json": empty_data_loader_metadata,
    "frequency_reference.json": empty_frequency_reference,
    "analysis_tool_catalog.json": empty_analysis_tool_catalog,
}

# Lists that should append (not replace) when LLM sends array values
LIST_APPEND_KEYS: dict[str, frozenset[str]] = {
    "gearbox_damage_history.json": frozenset({"nrel_table_5_damage"}),
    "analysis_tool_catalog.json": frozenset({"screening_sequence"}),
    "frequency_reference.json": frozenset({"envelope_bands_hz"}),
}


def patch_from_top_level_additions(
    filename: str,
    additions: dict[str, Any],
    *,
    rationale: str,
) -> ProposalPatch | None:
    """Turn LLM *_additions dict into merge/set/append operations on a knowledge file."""
    if not additions:
        return None

    list_keys = LIST_APPEND_KEYS.get(filename, frozenset())
    operations: list[dict[str, Any]] = []

    for key, value in additions.items():
        if key in list_keys and isinstance(value, list):
            operations.append({"op": "append_list", "path": key, "value": value})
        elif isinstance(value, dict):
            operations.append({"op": "merge_dict", "path": key, "value": value})
        elif isinstance(value, list):
            operations.append({"op": "set", "path": key, "value": value})
        else:
            operations.append({"op": "set", "path": key, "value": value})

    if not operations:
        return None
    return ProposalPatch(file=filename, operations=operations, rationale=rationale)


def patches_from_asset_extractions(
    extraction: dict[str, Any],
    *,
    rationale: str,
) -> list[ProposalPatch]:
    patches: list[ProposalPatch] = []
    for extraction_key, filename in ASSET_COMPILE_TARGETS.items():
        patch = patch_from_top_level_additions(
            filename,
            extraction.get(extraction_key) or {},
            rationale=rationale,
        )
        if patch is not None:
            patches.append(patch)
    return patches

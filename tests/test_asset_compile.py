"""Tests for asset knowledge compile patches."""

from __future__ import annotations

from src.gearbox_analyst.capabilities.knowledge_compile.asset_schemas import (
    patch_from_top_level_additions,
    patches_from_asset_extractions,
)


def test_patch_component_registry_additions() -> None:
    patch = patch_from_top_level_additions(
        "component_registry.json",
        {
            "overall_ratio": 81.49,
            "sensor_registry": {
                "AN3": {"stage_primary": "planetary_stage", "component": "ring_gear"}
            },
        },
        rationale="test",
    )
    assert patch is not None
    assert patch.file == "component_registry.json"
    paths = {op["path"] for op in patch.operations}
    assert "overall_ratio" in paths
    assert "sensor_registry" in paths


def test_patches_from_asset_extractions_multiple_files() -> None:
    patches = patches_from_asset_extractions(
        {
            "component_registry_additions": {"gearbox_name": "NREL GRC"},
            "frequency_reference_additions": {
                "gear_mesh_frequencies": {
                    "planet_to_ring": {"hz_at_1800": 36.45}
                }
            },
        },
        rationale="test",
    )
    files = {p.file for p in patches}
    assert "component_registry.json" in files
    assert "frequency_reference.json" in files

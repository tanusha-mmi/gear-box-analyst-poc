"""Tests for LLM extraction contract validation and normalization."""

from __future__ import annotations

from src.gearbox_analyst.capabilities.knowledge_compile.extraction_contract import (
    normalize_extraction,
    validate_extraction,
)
from src.gearbox_analyst.capabilities.knowledge_compile.knowledge_repair import (
    repair_knowledge_consistency,
)


def test_validate_rejects_empty_gear_train() -> None:
    errors = validate_extraction(
        {
            "gearbox_kinematics_additions": {
                "gear_train": {},
            }
        }
    )
    assert any("gear_train is empty" in err for err in errors)


def test_validate_rejects_invalid_bearing_keys() -> None:
    errors = validate_extraction(
        {
            "frequency_reference_additions": {
                "bearing_defect_frequencies": {
                    "HSS_A1": {
                        "outer_race_hz_1800rpm": 12.7,
                    }
                }
            }
        }
    )
    assert any("invalid key 'HSS_A1'" in err for err in errors)


def test_validate_accepts_canonical_bearing_shape() -> None:
    errors = validate_extraction(
        {
            "frequency_reference_additions": {
                "bearing_defect_frequencies": {
                    "HS-SH-A": {
                        "hz_at_1800": {"outer_race_bpfo": 8.49, "inner_race_bpfi": 11.51},
                        "hz_at_1200": {"outer_race_bpfo": 5.66, "inner_race_bpfi": 7.67},
                    }
                }
            }
        }
    )
    assert errors == []


def test_normalize_maps_bearing_alias_and_strips_empty_gear_train() -> None:
    normalized = normalize_extraction(
        {
            "frequency_reference_additions": {
                "bearing_defect_frequencies": {
                    "HSS_A1": {
                        "hz_at_1800": {"outer_race_bpfo": 8.49},
                        "hz_at_1200": {"outer_race_bpfo": 5.66},
                    }
                }
            },
            "gearbox_kinematics_additions": {
                "gear_train": {},
                "sensor_to_stage_mapping": {"AN5": "low_speed_stage"},
            },
        }
    )
    bearings = normalized["frequency_reference_additions"]["bearing_defect_frequencies"]
    assert "HS-SH-A" in bearings
    assert "gear_train" not in normalized["gearbox_kinematics_additions"]
    assert normalized["gearbox_kinematics_additions"]["sensor_to_stage_mapping"]["AN5"] == "low_speed_shaft"


def test_validate_rejects_invalid_stage_mapping() -> None:
    errors = validate_extraction(
        {
            "gearbox_kinematics_additions": {
                "sensor_to_stage_mapping": {
                    "AN3": "stage_ls",
                    "AN7": "high_speed_stage",
                }
            }
        }
    )
    assert any("stage_ls" in err for err in errors)


def test_hypothesis_only_extraction_passes_without_asset_fields() -> None:
    errors = validate_extraction(
        {
            "hypothesis_rule_additions": [
                {
                    "id": "rule_test",
                    "failure_mode": "scuffing",
                    "component": "hs_st_gear_set",
                    "source_ids": ["nrel_grc_benchmark"],
                    "confidence_if_matched": "high",
                    "evidence_pattern": {"sensors": ["AN7"], "analyses": ["gear_mesh_frequency"]},
                }
            ],
            "rationale": "test",
        }
    )
    assert errors == []


def test_validate_rejects_ims_gmf_confused_with_shaft_speed() -> None:
    errors = validate_extraction(
        {
            "frequency_reference_additions": {
                "gear_mesh_frequencies": {
                    "sun_shaft_to_intermediate": {
                        "hz_at_1800": 7.5,
                        "hz_at_1200": 5.0,
                    }
                }
            }
        }
    )
    assert any("sun_shaft_to_intermediate" in err and "172.5" in err for err in errors)


def test_repair_syncs_ims_gmf_from_kinematics() -> None:
    docs = {
        "gearbox_kinematics.json": {
            "derived_kinematics": {
                "intermediate_stage": {"gmf_hz": 172.5},
            }
        },
        "frequency_reference.json": {
            "gear_mesh_frequencies": {
                "sun_shaft_to_intermediate": {"hz_at_1800": 7.5, "hz_at_1200": 5.0},
            }
        },
    }
    notes = repair_knowledge_consistency(docs)
    gmf = docs["frequency_reference.json"]["gear_mesh_frequencies"]["sun_shaft_to_intermediate"]
    assert gmf["hz_at_1800"] == 172.5
    assert gmf["hz_at_1200"] == 115.0
    assert notes


def test_repair_restores_envelope_bands_when_list() -> None:
    docs = {"frequency_reference.json": {"envelope_bands_hz": []}}
    notes = repair_knowledge_consistency(docs)
    bands = docs["frequency_reference.json"]["envelope_bands_hz"]
    assert isinstance(bands, dict)
    assert bands
    assert notes

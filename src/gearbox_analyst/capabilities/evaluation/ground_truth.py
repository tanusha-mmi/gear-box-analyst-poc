"""NREL benchmark ground truth for evaluation."""

from __future__ import annotations

from dataclasses import dataclass

from src.gearbox_analyst.infrastructure.loaders.knowledge import KnowledgeStore


@dataclass(frozen=True)
class DamagedGroundTruth:
    """Verified teardown findings for the NREL damaged benchmark gearbox."""

    failure_mode_ids: frozenset[str]
    component_ids: frozenset[str]
    component_names: frozenset[str]
    damage_location_ids: frozenset[str]


def load_damaged_ground_truth(knowledge: KnowledgeStore) -> DamagedGroundTruth:
    """Union of all Table 5 damage locations on the damaged test gearbox."""
    locations = knowledge.raw("component_registry.json")["damage_locations"]
    failure_ids: set[str] = set()
    component_ids: set[str] = set()
    component_names: set[str] = set()
    damage_ids: set[str] = set()

    for damage_id, entry in locations.items():
        damage_ids.add(damage_id)
        component_ids.add(entry["component_id"])
        component_names.add(entry["name"])
        failure_ids.update(entry.get("verified_failures", []))

    return DamagedGroundTruth(
        failure_mode_ids=frozenset(failure_ids),
        component_ids=frozenset(component_ids),
        component_names=frozenset(component_names),
        damage_location_ids=frozenset(damage_ids),
    )


def normalize_component(value: str) -> str:
    return value.lower().replace(" ", "_").replace("-", "_").replace("/", "_")

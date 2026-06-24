"""Failure knowledge — enrich hypotheses from gear_failures.json."""

from __future__ import annotations

from typing import Any

from src.gearbox_analyst.domain.models import Hypothesis
from src.gearbox_analyst.infrastructure.loaders.knowledge import KnowledgeStore


def get_failure_mode(knowledge: KnowledgeStore, failure_mode_id: str) -> dict[str, Any]:
    """Return failure mode definition from gear_failures.json."""
    try:
        return knowledge.get_failure_mode(failure_mode_id)
    except KeyError:
        return {
            "id": failure_mode_id,
            "name": failure_mode_id.replace("_", " ").title(),
            "recommended_actions": [],
        }


def get_component_name(knowledge: KnowledgeStore, component_id: str) -> str:
    """Human-readable component label from component_registry damage_locations."""
    locations = knowledge.raw("component_registry.json").get("damage_locations", {})
    for entry in locations.values():
        if entry.get("component_id") == component_id:
            return str(entry.get("name", component_id))
    return component_id.replace("_", " ").title()


def get_recommended_actions(
    knowledge: KnowledgeStore,
    failure_mode_id: str,
) -> list[str]:
    mode = get_failure_mode(knowledge, failure_mode_id)
    actions = mode.get("recommended_actions", [])
    return [str(action) for action in actions]


def enrich_hypothesis(
    hypothesis: Hypothesis,
    knowledge: KnowledgeStore,
    rule_id: str = "",
) -> Hypothesis:
    """Attach display names and recommended actions from the knowledge base."""
    mode = get_failure_mode(knowledge, hypothesis.failure_mode_id)
    hypothesis.failure_mode_name = str(mode.get("name", hypothesis.failure_mode_id))
    hypothesis.component = get_component_name(knowledge, hypothesis.component)
    if not hypothesis.recommended_actions:
        hypothesis.recommended_actions = get_recommended_actions(
            knowledge, hypothesis.failure_mode_id
        )
    if rule_id and not hypothesis.evidence_ids:
        hypothesis.evidence_ids = []
    return hypothesis


def describe_failure_mode(knowledge: KnowledgeStore, failure_mode_id: str) -> str:
    mode = get_failure_mode(knowledge, failure_mode_id)
    return str(mode.get("description", ""))

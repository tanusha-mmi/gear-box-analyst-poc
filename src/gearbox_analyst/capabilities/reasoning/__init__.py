"""Evidence collection, failure knowledge, and hypothesis scoring."""

from src.gearbox_analyst.capabilities.reasoning.evidence import EvidenceBundle, EvidenceItem, collect_evidence
from src.gearbox_analyst.capabilities.reasoning.failure_knowledge import (
    enrich_hypothesis,
    get_component_name,
    get_failure_mode,
    get_recommended_actions,
)
from src.gearbox_analyst.capabilities.reasoning.hypotheses import RuleEvaluation, evaluate_hypotheses

__all__ = [
    "EvidenceBundle",
    "EvidenceItem",
    "RuleEvaluation",
    "collect_evidence",
    "enrich_hypothesis",
    "evaluate_hypotheses",
    "get_component_name",
    "get_failure_mode",
    "get_recommended_actions",
]

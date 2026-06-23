"""Build runtime hypothesis reasoning blocks from knowledge/reasoning.json."""

from __future__ import annotations

from typing import Any

from src.gearbox_analyst.capabilities.reasoning.evidence import EvidenceBundle
from src.gearbox_analyst.domain.models import Hypothesis
from src.gearbox_analyst.infrastructure.loaders.knowledge import KnowledgeStore


def get_reasoning_chain(knowledge: KnowledgeStore, rule_id: str) -> dict[str, Any] | None:
    if hasattr(knowledge, "get_reasoning_chain"):
        chain = knowledge.get_reasoning_chain(rule_id)
        if chain is not None:
            return chain
    chains = knowledge.raw("reasoning.json").get("chains", {})
    chain = chains.get(rule_id)
    return chain if isinstance(chain, dict) else None


def build_hypothesis_reasoning(
    hypothesis: Hypothesis,
    knowledge: KnowledgeStore,
    evidence: EvidenceBundle | None,
) -> tuple[str, list[dict[str, Any]]]:
    """
    Compose a conclusion reasoning block for a matched hypothesis.

    Returns (markdown reasoning block, source_citations with line numbers).
    """
    chain = get_reasoning_chain(knowledge, hypothesis.rule_id) if hypothesis.rule_id else None
    if not chain:
        return _fallback_reasoning(hypothesis, evidence), []

    parts: list[str] = []
    summary = chain.get("summary", "")
    if summary:
        parts.append(summary)

    steps = chain.get("steps", [])
    if steps:
        parts.append("")
        parts.append("**Reasoning steps:**")
        for index, step in enumerate(steps, start=1):
            text = step.get("text", "")
            kind = step.get("kind", "step")
            parts.append(f"{index}. ({kind}) {text}")

    if hypothesis.matched_conditions:
        parts.append("")
        parts.append("**Matched in this investigation:**")
        for condition in hypothesis.matched_conditions:
            parts.append(f"- {condition}")

    evidence_by_id = evidence.by_id() if evidence else {}
    cited = [eid for eid in hypothesis.evidence_ids if eid in evidence_by_id]
    if cited:
        parts.append("")
        parts.append("**Evidence driving the conclusion:**")
        for eid in cited:
            ev = evidence_by_id[eid].evidence
            val = f"{ev.value:.4f}" if ev.value is not None else "n/a"
            parts.append(
                f"- {eid}: `{ev.sensor_id}` `{ev.metric}` = {val} ({ev.status.value})"
            )

    source_citations = _resolve_source_citations(chain, knowledge)
    if source_citations:
        parts.append("")
        parts.append("**Source document support:**")
        for citation in source_citations:
            parts.append(f"- {_format_citation_line(citation, knowledge)}")

    return "\n".join(parts).strip(), source_citations


def attach_reasoning_to_hypothesis(
    hypothesis: Hypothesis,
    knowledge: KnowledgeStore,
    evidence: EvidenceBundle | None,
) -> None:
    """Populate hypothesis.reasoning_block and hypothesis.source_citations in place."""
    block, citations = build_hypothesis_reasoning(hypothesis, knowledge, evidence)
    hypothesis.reasoning_block = block
    hypothesis.source_citations = citations


def _resolve_source_citations(
    chain: dict[str, Any],
    knowledge: KnowledgeStore,
) -> list[dict[str, Any]]:
    citations: list[dict[str, Any]] = []
    for raw in chain.get("source_citations", []):
        if not isinstance(raw, dict):
            continue
        source_id = raw.get("source_id", "")
        citation = dict(raw)
        if source_id:
            try:
                source = knowledge.get_source(source_id)
                citation.setdefault("document", source.get("title", source_id))
            except KeyError:
                citation.setdefault("document", source_id)
        citations.append(citation)
    return citations


def _format_citation_line(citation: dict[str, Any], knowledge: KnowledgeStore) -> str:
    source_id = citation.get("source_id", "")
    document = citation.get("document") or source_id
    line_start = citation.get("line_start")
    line_end = citation.get("line_end")
    excerpt = citation.get("excerpt")

    from src.gearbox_analyst.capabilities.knowledge_compile.line_numbered_text import (
        format_line_ref,
    )

    line_part = format_line_ref(line_start, line_end)
    label = f"**{document}** (`{source_id}`)"
    if line_part:
        label += f", {line_part}"
    if excerpt:
        label += f' — "{excerpt[:200]}"'
    return label


def _fallback_reasoning(
    hypothesis: Hypothesis,
    evidence: EvidenceBundle | None,
) -> str:
    parts = [
        f"Rule `{hypothesis.rule_id}` matched with confidence `{hypothesis.confidence}` "
        f"for {hypothesis.failure_mode_name} on {hypothesis.component}."
    ]
    if hypothesis.matched_conditions:
        parts.append("Conditions met: " + "; ".join(hypothesis.matched_conditions))
    if hypothesis.evidence_ids:
        parts.append("Evidence: " + ", ".join(hypothesis.evidence_ids))
    return " ".join(parts)

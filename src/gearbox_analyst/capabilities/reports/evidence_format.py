"""Format evidence measurements and bibliography citations for reports."""

from __future__ import annotations

from src.gearbox_analyst.capabilities.reasoning.evidence import EvidenceItem
from src.gearbox_analyst.domain.case import CaseState
from src.gearbox_analyst.domain.models import Hypothesis
from src.gearbox_analyst.infrastructure.loaders.knowledge import KnowledgeStore


def describe_evidence_measurement(item: EvidenceItem, knowledge: KnowledgeStore | None = None) -> str:
    """Human-readable measurement line for a numbered evidence item."""
    ev = item.evidence
    val = f"{ev.value:.4f}" if ev.value is not None else "n/a"
    parts = [f"`{ev.sensor_id}` `{ev.metric}` = {val} ({ev.status.value})"]
    if ev.threshold is not None:
        parts.append(f"threshold {ev.threshold:.4f}")
    elif ev.baseline is not None and ev.baseline > 0:
        parts.append(f"baseline {ev.baseline:.4f}")
    if ev.tool_id:
        parts.append(f"tool `{ev.tool_id}`")
    if ev.notes:
        parts.append(ev.notes)
    if ev.source_id and knowledge:
        from src.gearbox_analyst.capabilities.knowledge_compile.line_numbered_text import (
            format_line_ref,
        )
        line_part = format_line_ref(ev.line_start, ev.line_end)
        if line_part:
            parts.append(f"source `{ev.source_id}` {line_part}")
    elif ev.source_id:
        parts.append(f"source `{ev.source_id}`")
    return "; ".join(parts)


def format_source_citation(
    knowledge: KnowledgeStore,
    source_id: str,
    *,
    line_start: int | None = None,
    line_end: int | None = None,
    excerpt: str | None = None,
) -> str:
    try:
        source = knowledge.get_source(source_id)
    except KeyError:
        return f"`{source_id}` (unknown source)"
    title = source.get("title", source_id)
    year = source.get("year")
    report_id = source.get("report_id")
    label = f"**{title}**"
    if report_id:
        label += f" (`{report_id}`)"
    if year:
        label += f" ({year})"
    label += f" — citation `{source_id}`"

    from src.gearbox_analyst.capabilities.knowledge_compile.line_numbered_text import (
        format_line_ref,
    )

    line_part = format_line_ref(line_start, line_end)
    if line_part:
        label += f", {line_part}"
    if excerpt:
        label += f' — "{excerpt[:200]}"'
    return label


def reasoning_block_lines(hyp: Hypothesis) -> list[str]:
    """Format the hypothesis conclusion reasoning block for reports."""
    if not hyp.reasoning_block:
        return []
    return [hyp.reasoning_block]


def evaluation_proof_lines(
    hyp: Hypothesis,
    case: CaseState,
    knowledge: KnowledgeStore,
) -> list[str]:
    """Matched rule conditions, measurements, and bibliography for one hypothesis."""
    lines: list[str] = []
    evidence_by_id = case.evidence.by_id() if case.evidence else {}

    if hyp.rule_id:
        lines.append(f"- **Rule:** `{hyp.rule_id}`")

    if hyp.matched_conditions:
        lines.append("- **Conditions met:**")
        for condition in hyp.matched_conditions:
            lines.append(f"  - {condition}")

    cited = [eid for eid in hyp.evidence_ids if eid in evidence_by_id]
    if cited:
        lines.append("- **Supporting measurements:**")
        for eid in cited:
            detail = describe_evidence_measurement(evidence_by_id[eid], knowledge)
            lines.append(f"  - {eid}: {detail}")

    if hyp.source_citations and not hyp.reasoning_block:
        lines.append("- **Source lines (document provenance):**")
        for citation in hyp.source_citations:
            sid = citation.get("source_id", "")
            lines.append(
                f"  - {format_source_citation(knowledge, sid, line_start=citation.get('line_start'), line_end=citation.get('line_end'), excerpt=citation.get('excerpt'))}"
            )
    elif hyp.source_ids and not hyp.reasoning_block:
        lines.append("- **Knowledge sources (why this rule applies):**")
        for source_id in hyp.source_ids:
            lines.append(f"  - {format_source_citation(knowledge, source_id)}")
    elif hyp.rule_id:
        for source in knowledge.sources_for_failure_mode(hyp.failure_mode_id):
            sid = source.get("id", "")
            if sid:
                lines.append(f"  - {format_source_citation(knowledge, sid)}")

    return lines

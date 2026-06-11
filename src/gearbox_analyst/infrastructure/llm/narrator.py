"""LLM narrator — prose executive summary from frozen investigation facts."""

from __future__ import annotations

import json
import re
from typing import Any

from src.gearbox_analyst.domain.case import CaseState
from src.gearbox_analyst.domain.models import EvidenceStatus
from src.gearbox_analyst.infrastructure.llm.client import LLMClient
from src.gearbox_analyst.infrastructure.llm.research_index import ResearchIndex, get_research_index
from src.gearbox_analyst.infrastructure.loaders.knowledge import KnowledgeStore


def build_narration_context(
    case: CaseState,
    knowledge: KnowledgeStore,
) -> dict[str, Any]:
    """Structured, citation-ready facts — the only inputs the narrator may use."""
    screening = case.screening
    bundle = case.bundle

    evidence_items: list[dict[str, Any]] = []
    if case.evidence:
        for item in case.evidence.items:
            ev = item.evidence
            if ev.status not in (EvidenceStatus.ALERT, EvidenceStatus.ALARM):
                continue
            evidence_items.append(
                {
                    "evidence_id": item.evidence_id,
                    "sensor_id": ev.sensor_id,
                    "metric": ev.metric,
                    "value": ev.value,
                    "baseline": ev.baseline,
                    "status": ev.status.value,
                    "notes": ev.notes,
                }
            )

    hypotheses: list[dict[str, Any]] = []
    for hyp in case.hypotheses[:3]:
        hypotheses.append(
            {
                "failure_mode": hyp.failure_mode_name,
                "failure_mode_id": hyp.failure_mode_id,
                "component": hyp.component,
                "confidence": hyp.confidence,
                "score": round(hyp.score, 3),
                "evidence_ids": hyp.evidence_ids,
                "recommended_actions": hyp.recommended_actions[:3],
                "sources": [
                    {
                        "id": s["id"],
                        "title": s.get("title"),
                        "report_id": s.get("report_id"),
                    }
                    for s in knowledge.sources_for_failure_mode(hyp.failure_mode_id)
                ],
            }
        )

    trend_highlights: list[str] = []
    if case.trend_summary:
        for sid, row in case.trend_summary.get("sensors", {}).items():
            if row.get("monotonic_rising") or row.get("status") in ("alert", "alarm"):
                trend_highlights.append(
                    f"{sid}: drift {row.get('drift_ratio', 1):.2f}x, status {row.get('status')}"
                )

    return {
        "recording": case.primary_recording.name if case.primary_recording else None,
        "condition": bundle.condition.value if bundle else None,
        "hss_rpm": bundle.hss_rpm if bundle else None,
        "alarm_sensors": screening.alarm_sensors if screening else [],
        "alert_sensors": screening.alert_sensors if screening else [],
        "leading_hypothesis": hypotheses[0] if hypotheses else None,
        "runner_up_hypotheses": hypotheses[1:],
        "evidence_items": evidence_items,
        "trend_highlights": trend_highlights,
        "open_questions": case.open_questions,
        "investigation_steps": case.step_count,
    }


def generate_executive_narrative(
    case: CaseState,
    knowledge: KnowledgeStore,
    *,
    use_rag: bool = False,
    client: LLMClient | None = None,
    research_index: ResearchIndex | None = None,
) -> str | None:
    """
    Generate a prose executive summary. Returns None when LLM unavailable.

    The model must not introduce facts beyond narration_context and optional RAG excerpts.
    """
    client = client or LLMClient()
    if not client.available:
        return None

    context = build_narration_context(case, knowledge)
    rag_excerpts: list[str] = []
    if use_rag:
        index = research_index or get_research_index()
        query_parts: list[str] = []
        if context.get("leading_hypothesis"):
            top = context["leading_hypothesis"]
            query_parts.extend(
                [top.get("failure_mode", ""), top.get("component", ""), top.get("failure_mode_id", "")]
            )
        if context.get("trend_highlights"):
            query_parts.append("IMS trend intermediate stage")
        query = " ".join(p for p in query_parts if p)
        for chunk in index.search(query, top_k=3):
            rag_excerpts.append(f"[{chunk.doc_id} / {chunk.section}]\n{chunk.text[:800]}")

    system = (
        "You are a wind-turbine gearbox vibration analyst writing an executive summary. "
        "Use ONLY the JSON facts provided. Do not invent sensors, metrics, failure modes, "
        "or evidence IDs. Cite evidence IDs in square brackets when referencing measurements "
        "(e.g. [E3]). Keep to 2–4 short paragraphs, plain language, suitable for a plant manager. "
        "If the case is healthy or inconclusive, say so clearly."
    )
    user_payload: dict[str, Any] = {"frozen_facts": context}
    if rag_excerpts:
        user_payload["background_excerpts"] = rag_excerpts
        user_payload["_note"] = (
            "Background excerpts are context only; do not treat them as new case evidence."
        )

    raw = client.complete(system, json.dumps(user_payload, indent=2))
    if not raw:
        return None
    return _sanitize_narrative(raw)


def _sanitize_narrative(text: str) -> str:
    """Strip markdown headings the narrator should not add."""
    lines = [ln for ln in text.strip().splitlines() if not ln.startswith("# ")]
    return "\n".join(lines).strip()


def format_template_summary(case: CaseState) -> str:
    """Deterministic fallback when LLM is unavailable."""
    if not case.screening:
        return "Investigation incomplete — screening was not performed."

    alarms = case.screening.alarm_sensors
    alerts = case.screening.alert_sensors
    if not alarms and not alerts and not case.hypotheses:
        return (
            "All monitored sensors are within healthy RMS baselines. "
            "No failure hypothesis is supported by this recording."
        )

    parts: list[str] = []
    if alarms or alerts:
        parts.append(
            f"Screening found {len(alarms)} alarm and {len(alerts)} alert sensor(s) "
            f"versus healthy baselines."
        )
    if case.hypotheses:
        top = case.hypotheses[0]
        cited = ", ".join(top.evidence_ids) or "no direct citations"
        parts.append(
            f"The leading diagnosis is {top.failure_mode_name} on {top.component} "
            f"(confidence {top.confidence}, score {top.score:.2f}), supported by {cited}."
        )
    if case.trend_summary and case.trend_summary.get("notes"):
        parts.append(case.trend_summary["notes"][0])
    return " ".join(parts)

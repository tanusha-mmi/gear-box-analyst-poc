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
    return build_detailed_executive_summary(case)


def build_detailed_executive_summary(case: CaseState) -> str:
    """
    Multi-paragraph executive summary from frozen investigation facts.

    Matches the depth of narrated reports without requiring an LLM.
    """
    if not case.screening:
        return "Investigation incomplete — screening was not performed."

    lines: list[str] = []
    rec = case.primary_recording.name if case.primary_recording else "recording"
    rpm = case.bundle.hss_rpm if case.bundle else None
    rpm_s = f"≈{rpm:.0f} rpm" if rpm else "nominal speed"

    lines.append(f"**Executive Summary — Gearbox Vibration Review ({rec})**")
    lines.append("")

    alarms = list(case.screening.alarm_sensors)
    alerts = list(case.screening.alert_sensors)

    def _cited_rms(sensor_id: str) -> str | None:
        for item in case.evidence.items if case.evidence else []:
            ev = item.evidence
            if ev.sensor_id == sensor_id and ev.metric == "rms":
                if ev.status in (EvidenceStatus.ALERT, EvidenceStatus.ALARM):
                    return item.evidence_id
        return None

    if alarms or alerts:
        alarm_bits: list[str] = []
        for sid in alarms:
            eid = _cited_rms(sid) or sid
            row = case.screening.sensors.get(sid)
            ratio = f"{row.ratio_to_baseline:.2f}×" if row and row.ratio_to_baseline else "elevated"
            alarm_bits.append(f"{sid} ({ratio} baseline" + (f", {eid}" if eid.startswith("E") else "") + ")")
        alert_bits: list[str] = []
        for sid in alerts:
            eid = _cited_rms(sid) or sid
            row = case.screening.sensors.get(sid)
            ratio = f"{row.ratio_to_baseline:.2f}×" if row and row.ratio_to_baseline else "elevated"
            alert_bits.append(f"{sid} ({ratio} baseline" + (f", {eid}" if eid.startswith("E") else "") + ")")

        parts: list[str] = [f"The HSS run at {rpm_s} shows"]
        if alarm_bits:
            parts.append(f"**alarm** conditions on {', '.join(alarm_bits)}")
        if alert_bits:
            joiner = " and " if alarm_bits else ""
            parts.append(f"{joiner}**alert** levels on {', '.join(alert_bits)}")
        parts.append("versus healthy baselines.")
        lines.append(" ".join(parts))

        specialty: list[str] = []
        for item in case.evidence.items if case.evidence else []:
            ev = item.evidence
            if ev.status not in (EvidenceStatus.ALERT, EvidenceStatus.ALARM):
                continue
            if ev.metric == "rms":
                continue
            val = f"{ev.value:.4f}" if ev.value is not None else "elevated"
            specialty.append(f"{ev.metric} on {ev.sensor_id} ({val}, {item.evidence_id})")
        if specialty:
            lines.append(
                "Additional elevated metrics: "
                + "; ".join(specialty[:6])
                + ("." if len(specialty) <= 6 else "; …")
            )
    elif not case.hypotheses:
        lines.append(
            "All monitored sensors are within healthy RMS baselines. "
            "No failure hypothesis is supported by this recording."
        )
        return "\n".join(lines)

    if case.hypotheses:
        top = case.hypotheses[0]
        cited = ", ".join(top.evidence_ids) or "screening evidence"
        lines.append("")
        lines.append(
            f"The **leading hypothesis** is **{top.failure_mode_name}** on **{top.component}** "
            f"(confidence: **{top.confidence}**, score **{top.score:.2f}**), "
            f"supported by {cited}."
        )
        if top.recommended_actions:
            actions = "; ".join(top.recommended_actions[:3])
            lines.append(f"Recommended actions: {actions}.")

        runners = case.hypotheses[1:3]
        if runners:
            runner_bits: list[str] = []
            for hyp in runners:
                ev = ", ".join(hyp.evidence_ids) or "related evidence"
                runner_bits.append(
                    f"**{hyp.failure_mode_name}** on {hyp.component} "
                    f"(score {hyp.score:.2f}, {ev})"
                )
            lines.append("")
            lines.append(
                "**Runner-up hypotheses:** " + "; ".join(runner_bits) + "."
            )

    if case.trend_summary and case.trend_summary.get("notes"):
        lines.append("")
        lines.append(case.trend_summary["notes"][0])

    if case.open_questions:
        lines.append("")
        lines.append(
            f"The investigation recorded **{case.step_count}** steps; "
            f"{len(case.open_questions)} open question(s) remain for follow-up."
        )

    return "\n".join(lines)

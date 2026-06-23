"""Markdown report from agentic investigation — includes action trace."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

from src.gearbox_analyst.capabilities.reasoning.failure_knowledge import describe_failure_mode
from src.gearbox_analyst.capabilities.reports.disambiguation import build_disambiguation_notes
from src.gearbox_analyst.capabilities.reports.paths import (
    build_report_path,
    build_sensor_map_path,
)
from src.gearbox_analyst.capabilities.reports.sensor_diagram import (
    generate_annotated_sensor_diagram,
    render_screening_table_lines,
    render_sensor_map_section,
)
from src.gearbox_analyst.capabilities.reports.evidence_format import evaluation_proof_lines
from src.gearbox_analyst.capabilities.reasoning.hypotheses import evaluate_hypotheses
from src.gearbox_analyst.domain.case import CaseState, InvestigationStatus
from src.gearbox_analyst.domain.constants import REPORTS_DIR, SENSOR_IDS
from src.gearbox_analyst.domain.models import EvidenceStatus
from src.gearbox_analyst.infrastructure.loaders import load_knowledge
from src.gearbox_analyst.infrastructure.loaders.knowledge import KnowledgeStore
from src.gearbox_analyst.infrastructure.llm.narrator import (
    build_detailed_executive_summary,
    format_template_summary,
    generate_executive_narrative,
)


def _ensure_case_hypotheses(case: CaseState, knowledge: KnowledgeStore) -> None:
    """Re-score hypotheses at report time if the investigation ended without rankings."""
    if case.evidence is None or case.hypotheses:
        return
    case.hypotheses = evaluate_hypotheses(case.evidence, knowledge, case.screening)


def write_investigation_report(
    case: CaseState,
    output_dir: Path | None = None,
    knowledge: KnowledgeStore | None = None,
    *,
    narrate: bool = False,
    use_rag: bool = False,
) -> Path:
    out_dir = output_dir or REPORTS_DIR
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = case.primary_recording.stem if case.primary_recording else case.case_id[:8]
    when = datetime.now(timezone.utc)
    path = build_report_path(out_dir, stem, "agentic_report", when=when)
    knowledge = knowledge or load_knowledge()
    _ensure_case_hypotheses(case, knowledge)
    sensor_map_path: Path | None = None
    if case.screening is not None:
        map_path = build_sensor_map_path(out_dir, stem, when=when)
        if generate_annotated_sensor_diagram(case.screening, map_path):
            sensor_map_path = map_path
    path.write_text(
        _render(
            case,
            knowledge,
            narrate=narrate,
            use_rag=use_rag,
            sensor_map_path=sensor_map_path,
        ),
        encoding="utf-8",
    )
    return path


def _health_label(case: CaseState) -> tuple[str, str]:
    screening = case.screening
    if not screening:
        return "UNKNOWN", "Screening not completed."

    alarms = len(screening.alarm_sensors)
    alerts = len(screening.alert_sensors)
    if alarms == 0 and alerts == 0:
        return "HEALTHY", "All sensors within healthy RMS baseline thresholds."

    top = case.hypotheses[0] if case.hypotheses else None
    if alarms >= 3 or (top and top.confidence == "high" and top.score >= 0.75):
        detail = (
            f"{alarms} sensor(s) in alarm, {alerts} in alert. "
            f"Primary concern: {top.failure_mode_name} @ {top.component}."
            if top
            else f"{alarms} sensor(s) in alarm, {alerts} in alert."
        )
        return "DEGRADED — INVESTIGATE", detail

    return "MONITOR", f"{alarms} alarm(s), {alerts} alert(s) vs healthy baseline."


def _provenance_lines(case: CaseState, knowledge: KnowledgeStore) -> list[str]:
    if not case.hypotheses:
        return []

    seen: set[str] = set()
    lines: list[str] = []
    for hyp in case.hypotheses[:3]:
        for source in knowledge.sources_for_failure_mode(hyp.failure_mode_id):
            sid = source["id"]
            if sid in seen:
                continue
            seen.add(sid)
            title = source.get("title", sid)
            report_id = source.get("report_id")
            year = source.get("year")
            label = f"**{title}**"
            if report_id:
                label += f" (`{report_id}`)"
            if year:
                label += f" ({year})"
            lines.append(f"- {label}")
    return lines


def _render(
    case: CaseState,
    knowledge: KnowledgeStore,
    *,
    narrate: bool = False,
    use_rag: bool = False,
    sensor_map_path: Path | None = None,
) -> str:
    lines: list[str] = []
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    rec = case.primary_recording
    bundle = case.bundle
    health_label, health_detail = _health_label(case)

    lines.append("# Agentic Gearbox Vibration Analysis Report")
    lines.append("")
    lines.append(f"**Case ID:** `{case.case_id}`")
    lines.append(f"**Recording:** `{rec.name if rec else 'n/a'}`")
    lines.append(f"**Planner:** {case.planner_mode}")
    lines.append(f"**Knowledge version:** {case.knowledge_version or knowledge.knowledge_version}")
    lines.append(f"**Status:** {case.status.value}")
    if bundle:
        lines.append(f"**Condition:** {bundle.condition.value}")
        lines.append(f"**HSS speed:** {bundle.hss_rpm:.1f} rpm")
        lines.append(f"**Duration:** {bundle.duration_seconds:.1f} s @ {bundle.sample_rate_hz:.0f} Hz")
    lines.append(f"**Generated:** {now}")
    lines.append("")
    lines.append("---")
    lines.append("")

    lines.append("## Executive summary")
    lines.append("")
    if narrate:
        narrative = generate_executive_narrative(
            case, knowledge, use_rag=use_rag
        ) or build_detailed_executive_summary(case)
        lines.append(narrative)
        lines.append("")
        lines.append(f"**Overall health:** {health_label}")
    else:
        lines.append(build_detailed_executive_summary(case))
        lines.append("")
        lines.append(f"**Overall health:** {health_label}")
    lines.append("")
    if case.hypotheses:
        top = case.hypotheses[0]
        lines.append(
            f"**Leading hypothesis:** {top.failure_mode_name} on {top.component} "
            f"(confidence: {top.confidence}, score: {top.score:.2f})"
        )
    else:
        lines.append("**Leading hypothesis:** None — investigation inconclusive.")
    lines.append("")

    if case.screening:
        lines.extend(render_sensor_map_section(sensor_map_path))
        lines.append("## Sensor screening (RMS vs healthy baseline)")
        lines.append("")
        lines.extend(render_screening_table_lines(case.screening))

    if case.trend_summary:
        lines.append("## Trend analysis (multi-recording)")
        lines.append("")
        labels = case.trend_summary.get("recording_labels", [])
        lines.append(
            f"Compared **{case.trend_summary.get('recording_count', len(labels))}** "
            f"recordings: {', '.join(labels) or 'n/a'}"
        )
        lines.append("")
        sensors = case.trend_summary.get("sensors", {})
        if sensors:
            lines.append(
                "| Sensor | First RMS | Last RMS | Drift | vs Baseline | Status | Trend |"
            )
            lines.append(
                "|--------|-----------|----------|-------|-------------|--------|-------|"
            )
            for sid in SENSOR_IDS:
                row = sensors.get(sid)
                if not row:
                    continue
                baseline = row.get("ratio_to_baseline")
                baseline_s = f"{baseline:.2f}×" if baseline is not None else "—"
                drift = row.get("drift_ratio")
                drift_s = f"{drift:.2f}×" if drift is not None else "—"
                trend = "rising" if row.get("monotonic_rising") else "mixed"
                lines.append(
                    f"| {sid} | {row.get('first_value', 0):.4f} | "
                    f"{row.get('last_value', 0):.4f} | {drift_s} | {baseline_s} | "
                    f"{row.get('status', '—')} | {trend} |"
                )
            lines.append("")
        for note in case.trend_summary.get("notes", []):
            lines.append(f"- {note}")
        lines.append("")

    if case.evidence:
        elevated = [
            item
            for item in case.evidence.items
            if item.evidence.status in (EvidenceStatus.ALERT, EvidenceStatus.ALARM)
        ]
        lines.append("## Key evidence")
        lines.append("")
        lines.append("Elevated metrics (alert/alarm) cited in hypotheses:")
        lines.append("")
        if elevated:
            lines.append(
                "| ID | Sensor | Metric | Value | Baseline | Status | Notes |"
            )
            lines.append(
                "|----|--------|--------|-------|----------|--------|-------|"
            )
            for item in elevated:
                ev = item.evidence
                val = f"{ev.value:.4f}" if ev.value is not None else "—"
                baseline = f"{ev.baseline:.4f}" if ev.baseline is not None else "—"
                notes = ev.notes or ""
                lines.append(
                    f"| {item.evidence_id} | {ev.sensor_id} | {ev.metric} | "
                    f"{val} | {baseline} | {ev.status.value} | {notes} |"
                )
        else:
            lines.append("_No elevated evidence items._")
        lines.append("")

    if case.hypotheses:
        lines.append("## Failure hypotheses (ranked)")
        lines.append("")
        for i, hyp in enumerate(case.hypotheses[:5], start=1):
            lines.append(f"### {i}. {hyp.failure_mode_name} — {hyp.component}")
            lines.append("")
            lines.append(f"- **Confidence:** {hyp.confidence} (score {hyp.score:.2f})")
            lines.append(f"- **Failure mode ID:** `{hyp.failure_mode_id}`")
            if hyp.evidence_ids:
                lines.append(f"- **Evidence:** {', '.join(hyp.evidence_ids)}")
            proof_lines = evaluation_proof_lines(hyp, case, knowledge)
            if hyp.reasoning_block:
                lines.append("")
                lines.append("**Why this hypothesis:**")
                lines.append("")
                lines.append(hyp.reasoning_block)
            elif proof_lines:
                lines.append("")
                lines.append("**Evaluation proofs:**")
                lines.extend(proof_lines)
            elif not hyp.evidence_ids:
                lines.append("- **Evidence:** none cited")
            lines.append("")
            description = describe_failure_mode(knowledge, hyp.failure_mode_id)
            if description:
                lines.append(description)
                lines.append("")
            if hyp.recommended_actions:
                lines.append("**Recommended actions:**")
                for action in hyp.recommended_actions:
                    lines.append(f"- {action}")
                lines.append("")

    provenance = _provenance_lines(case, knowledge)
    if provenance:
        lines.append("## Knowledge provenance")
        lines.append("")
        lines.append("Bibliography entries linked to ranked failure hypotheses:")
        lines.append("")
        lines.extend(provenance)
        lines.append("")

    disambiguation = build_disambiguation_notes(case, knowledge)
    if disambiguation:
        lines.append("## Diagnostic disambiguation")
        lines.append("")
        for note in disambiguation:
            lines.append(f"- {note}")
        lines.append("")

    lines.append("## Recommended actions (consolidated)")
    lines.append("")
    seen: set[str] = set()
    consolidated: list[str] = []
    for hyp in case.hypotheses:
        for action in hyp.recommended_actions:
            if action in seen:
                continue
            seen.add(action)
            consolidated.append(f"- {action}")
    lines.extend(consolidated or ["- Continue routine monitoring."])
    lines.append("")

    lines.append("## Investigation trace (agent actions)")
    lines.append("")
    lines.append("| Step | Tool | Rationale | Result |")
    lines.append("|------|------|-----------|--------|")
    for action in case.actions:
        args = ", ".join(f"{k}={v}" for k, v in action.tool_call.arguments.items())
        tool = action.tool_call.tool_name
        if args:
            tool = f"{tool}({args})"
        rationale = action.tool_call.rationale.replace("|", "/")[:60]
        result = action.result.message or action.result.error or "ok"
        result = result.replace("|", "/")[:50]
        lines.append(f"| {action.step} | `{tool}` | {rationale} | {result} |")
    lines.append("")

    if case.open_questions:
        lines.append("## Open questions")
        lines.append("")
        for q in case.open_questions:
            lines.append(f"- {q}")
        lines.append("")

    if case.notes:
        lines.append("## Investigation notes")
        lines.append("")
        for note in case.notes:
            lines.append(f"- {note}")
        lines.append("")

    if case.status == InvestigationStatus.FAILED:
        lines.append("> Investigation failed — see trace above.")
        lines.append("")

    lines.append("---")
    lines.append("")
    lines.append(
        "_Agentic report — conclusions trace to numbered evidence and investigation steps._"
    )
    lines.append("")

    return "\n".join(lines)

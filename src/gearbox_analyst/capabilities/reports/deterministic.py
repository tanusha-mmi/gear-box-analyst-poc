"""Generate analyst-style markdown reports from pipeline results."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from src.gearbox_analyst.domain.constants import REPORTS_DIR
from src.gearbox_analyst.domain.case import CaseState
from src.gearbox_analyst.domain.models import AnalysisResult, EvidenceStatus, Hypothesis, SignalBundle
from src.gearbox_analyst.infrastructure.loaders.baseline_store import BaselineStore
from src.gearbox_analyst.infrastructure.loaders.knowledge import KnowledgeStore
from src.gearbox_analyst.infrastructure.loaders.signal import load_mat_signal
from src.gearbox_analyst.capabilities.diagnostics.execution import AnalysisPlan, build_analysis_plan, execute_analysis_plan
from src.gearbox_analyst.capabilities.screening.screening import ScreeningResult, screen_recording
from src.gearbox_analyst.capabilities.reasoning.evidence import EvidenceBundle, collect_evidence
from src.gearbox_analyst.capabilities.reports.evidence_format import evaluation_proof_lines
from src.gearbox_analyst.capabilities.reasoning.failure_knowledge import describe_failure_mode
from src.gearbox_analyst.capabilities.reasoning.hypotheses import evaluate_hypotheses
from src.gearbox_analyst.capabilities.reports.paths import (
    build_report_path,
    build_sensor_map_path,
)
from src.gearbox_analyst.capabilities.reports.sensor_diagram import (
    generate_annotated_sensor_diagram,
    render_screening_table_lines,
    render_sensor_map_section,
)


@dataclass
class PipelineResult:
    """Full Phase 1 pipeline output for one recording."""

    bundle: SignalBundle
    screening: ScreeningResult
    plan: AnalysisPlan
    analysis_results: list[AnalysisResult]
    evidence: EvidenceBundle
    hypotheses: list[Hypothesis]


def run_pipeline(
    mat_file: Path,
    knowledge: KnowledgeStore | None = None,
    baselines: BaselineStore | None = None,
) -> PipelineResult:
    """Execute screening → planning → analysis → evidence → hypotheses."""
    from src.gearbox_analyst.infrastructure.loaders import load_baselines, load_knowledge

    knowledge = knowledge or load_knowledge()
    baselines = baselines or load_baselines()

    bundle = load_mat_signal(mat_file, knowledge=knowledge)
    screening = screen_recording(bundle, baselines, knowledge)
    plan = build_analysis_plan(screening, knowledge)
    analysis_results = execute_analysis_plan(bundle, plan, knowledge)
    evidence = collect_evidence(
        screening, analysis_results, baselines, knowledge, bundle=bundle
    )
    hypotheses = evaluate_hypotheses(evidence, knowledge, screening)

    return PipelineResult(
        bundle=bundle,
        screening=screening,
        plan=plan,
        analysis_results=analysis_results,
        evidence=evidence,
        hypotheses=hypotheses,
    )


def _health_summary(result: PipelineResult) -> tuple[str, str]:
    alarms = len(result.screening.alarm_sensors)
    alerts = len(result.screening.alert_sensors)

    if alarms == 0 and alerts == 0:
        return "HEALTHY", "All sensors within healthy RMS baseline thresholds."

    top = result.hypotheses[0] if result.hypotheses else None
    if alarms >= 3 or (top and top.confidence == "high" and top.score >= 0.75):
        detail = (
            f"{alarms} sensor(s) in alarm, {alerts} in alert. "
            f"Primary concern: {top.failure_mode_name} @ {top.component}."
            if top
            else f"{alarms} sensor(s) in alarm, {alerts} in alert."
        )
        return "DEGRADED — INVESTIGATE", detail

    return "MONITOR", f"{alarms} alarm(s), {alerts} alert(s) vs healthy baseline."


def _evidence_table_rows(evidence: EvidenceBundle) -> list[str]:
    rows: list[str] = []
    for item in evidence.items:
        ev = item.evidence
        if ev.value is None:
            continue
        baseline = f"{ev.baseline:.4f}" if ev.baseline is not None else "—"
        rows.append(
            f"| {item.evidence_id} | {ev.sensor_id} | {ev.metric} | "
            f"{ev.value:.4f} | {baseline} | {ev.status.value} | {ev.tool_id} |"
        )
    return rows


def render_markdown_report(
    result: PipelineResult,
    knowledge: KnowledgeStore,
    *,
    sensor_map_path: Path | None = None,
) -> str:
    """Build a markdown analyst report from pipeline results."""
    bundle = result.bundle
    screening = result.screening
    evidence = result.evidence
    hypotheses = result.hypotheses
    health_label, health_detail = _health_summary(result)
    generated_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    lines: list[str] = [
        "# Gearbox Vibration Analysis Report",
        "",
        f"**Recording:** `{bundle.source_path.name}`  ",
        f"**Condition:** {bundle.condition.value}  ",
        f"**HSS speed:** {bundle.hss_rpm:.1f} rpm  ",
        f"**Duration:** {bundle.duration_seconds:.1f} s @ {bundle.sample_rate_hz:.0f} Hz  ",
        f"**Generated:** {generated_at}  ",
        "",
        "---",
        "",
        "## Executive summary",
        "",
        f"**Overall health:** {health_label}  ",
        f"{health_detail}",
        "",
    ]

    if hypotheses:
        top = hypotheses[0]
        lines.extend(
            [
                f"**Leading hypothesis:** {top.failure_mode_name} on {top.component} "
                f"(confidence: {top.confidence}, score: {top.score:.2f})",
                "",
            ]
        )
    else:
        lines.extend(["**Leading hypothesis:** None matched rule engine criteria.", ""])

    lines.extend(["---", ""])
    lines.extend(render_sensor_map_section(sensor_map_path))
    lines.append("## Sensor screening (RMS vs healthy baseline)")
    lines.append("")
    lines.extend(render_screening_table_lines(screening))
    lines.extend(
        [
            "---",
            "",
            "## Key evidence",
            "",
            "Elevated metrics (alert/alarm) cited in hypotheses:",
            "",
        ]
    )

    elevated = [
        item
        for item in evidence.items
        if item.evidence.status in (EvidenceStatus.ALERT, EvidenceStatus.ALARM)
    ]
    if elevated:
        lines.extend(
            [
                "| ID | Sensor | Metric | Value | Baseline | Status | Notes |",
                "|----|--------|--------|-------|----------|--------|-------|",
            ]
        )
        for item in elevated:
            ev = item.evidence
            baseline = f"{ev.baseline:.4f}" if ev.baseline is not None else "—"
            lines.append(
                f"| {item.evidence_id} | {ev.sensor_id} | {ev.metric} | "
                f"{ev.value:.4f} | {baseline} | {ev.status.value} | {ev.notes} |"
            )
    else:
        lines.append("_No elevated evidence — recording appears within normal limits._")

    lines.extend(["", "---", "", "## Failure hypotheses (ranked)", ""])

    if not hypotheses:
        lines.append("_No hypotheses matched. Review raw evidence or adjust thresholds._")
    else:
        for index, hyp in enumerate(hypotheses, start=1):
            lines.extend(
                [
                    f"### {index}. {hyp.failure_mode_name} — {hyp.component}",
                    "",
                    f"- **Confidence:** {hyp.confidence} (score {hyp.score:.2f})",
                    f"- **Failure mode ID:** `{hyp.failure_mode_id}`",
                    f"- **Evidence:** {', '.join(hyp.evidence_ids) or 'none'}",
                    "",
                ]
            )
            if hyp.reasoning_block:
                lines.append("**Why this hypothesis:**")
                lines.append("")
                lines.append(hyp.reasoning_block)
                lines.append("")
            proof_lines = evaluation_proof_lines(hyp, CaseState(evidence=evidence), knowledge)
            if proof_lines:
                lines.append("**Evaluation proofs:**")
                lines.extend(proof_lines)
                lines.append("")
            description = describe_failure_mode(knowledge, hyp.failure_mode_id)
            if description:
                lines.append(f"{description}")
                lines.append("")
            if hyp.recommended_actions:
                lines.append("**Recommended actions:**")
                for action in hyp.recommended_actions:
                    lines.append(f"- {action}")
                lines.append("")

    lines.extend(["---", "", "## Recommended actions (consolidated)", ""])

    seen_actions: set[str] = set()
    action_lines: list[str] = []
    for hyp in hypotheses:
        for action in hyp.recommended_actions:
            if action in seen_actions:
                continue
            seen_actions.add(action)
            action_lines.append(f"- {action}")
    lines.extend(action_lines or ["- Continue routine monitoring."])

    lines.extend(["", "---", "", "## Full evidence log", ""])
    lines.extend(
        [
            "| ID | Sensor | Metric | Value | Baseline | Status | Tool |",
            "|----|--------|--------|-------|----------|--------|------|",
        ]
    )
    lines.extend(_evidence_table_rows(evidence))

    lines.extend(
        [
            "",
            "---",
            "",
            "## Analysis trace",
            "",
            f"- Deep-dive tools executed: {len(result.plan.unique_pairs())}",
            f"- Evidence items collected: {len(evidence.items)}",
            f"- Hypothesis rules matched: {len(hypotheses)}",
            "",
            "_Phase 1 rule-based report — all conclusions trace to numbered evidence._",
        ]
    )

    return "\n".join(lines) + "\n"


def write_report(
    markdown: str,
    mat_file: Path,
    output_dir: Path | None = None,
    *,
    when: datetime | None = None,
) -> Path:
    """Write markdown report to disk and return the output path."""
    output_dir = output_dir or REPORTS_DIR
    output_dir.mkdir(parents=True, exist_ok=True)
    stem = mat_file.stem
    report_path = build_report_path(output_dir, stem, "analysis_report", when=when)
    report_path.write_text(markdown, encoding="utf-8")
    return report_path


def analyze_and_report(
    mat_file: Path,
    output_dir: Path | None = None,
    knowledge: KnowledgeStore | None = None,
    baselines: BaselineStore | None = None,
) -> tuple[PipelineResult, Path]:
    """Run full pipeline and write markdown report."""
    from src.gearbox_analyst.infrastructure.loaders import load_baselines, load_knowledge

    knowledge = knowledge or load_knowledge()
    baselines = baselines or load_baselines()
    result = run_pipeline(mat_file, knowledge=knowledge, baselines=baselines)
    when = datetime.now(timezone.utc)
    output_dir = output_dir or REPORTS_DIR
    output_dir.mkdir(parents=True, exist_ok=True)
    stem = mat_file.stem
    sensor_map_path: Path | None = None
    map_path = build_sensor_map_path(output_dir, stem, when=when)
    if generate_annotated_sensor_diagram(result.screening, map_path):
        sensor_map_path = map_path
    markdown = render_markdown_report(
        result, knowledge, sensor_map_path=sensor_map_path
    )
    report_path = write_report(
        markdown, mat_file, output_dir=output_dir, when=when
    )
    return result, report_path

"""Tool implementations — thin wrappers over loaders and analysis."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from src.gearbox_analyst.domain.case import CaseState, ToolResult
from src.gearbox_analyst.domain.constants import SENSOR_IDS
from src.gearbox_analyst.domain.models import EvidenceStatus
from src.gearbox_analyst.infrastructure.loaders import load_baselines, load_knowledge, load_mat_signal
from src.gearbox_analyst.infrastructure.loaders.baseline_store import BaselineStore
from src.gearbox_analyst.infrastructure.loaders.knowledge import KnowledgeStore
from src.gearbox_analyst.capabilities.diagnostics.execution import (
    BEARING_MONITORING_GROUP,
    GMF_BAND_BY_SENSOR,
    is_bearing_sensor,
    is_gear_mesh_sensor,
    run_analysis_tool,
)
from src.gearbox_analyst.capabilities.screening.screening import screen_recording
from src.gearbox_analyst.capabilities.reasoning.evidence import collect_evidence
from src.gearbox_analyst.capabilities.reasoning.hypotheses import evaluate_hypotheses
from src.gearbox_analyst.capabilities.trend.compare import compare_recording_trends


def tool_load_recording(
    case: CaseState,
    knowledge: KnowledgeStore,
    *,
    mat_file: str | None = None,
) -> ToolResult:
    path = Path(mat_file) if mat_file else case.primary_recording
    if path is None:
        return ToolResult(False, "load_recording", error="No recording path")
    if not path.exists():
        return ToolResult(False, "load_recording", error=f"File not found: {path}")

    bundle = load_mat_signal(path, knowledge=knowledge)
    case.bundle = bundle
    if path not in case.recording_paths:
        case.recording_paths.insert(0, path.resolve())

    return ToolResult(
        success=True,
        tool_name="load_recording",
        message=f"Loaded {path.name}: condition={bundle.condition.value}, hss_rpm={bundle.hss_rpm:.1f}",
        data={
            "source": str(bundle.source_path),
            "condition": bundle.condition.value,
            "hss_rpm": bundle.hss_rpm,
            "duration_seconds": bundle.duration_seconds,
            "sample_rate_hz": bundle.sample_rate_hz,
        },
    )


def tool_screen_recording(
    case: CaseState,
    baselines: BaselineStore,
    knowledge: KnowledgeStore,
) -> ToolResult:
    if case.bundle is None:
        return ToolResult(False, "screen_recording", error="Recording not loaded")

    case.screening = screen_recording(case.bundle, baselines, knowledge)
    alarms = case.screening.alarm_sensors
    alerts = case.screening.alert_sensors

    if alarms:
        case.open_questions.append(
            f"Alarm on {', '.join(alarms)} — which stage/component is most likely?"
        )

    return ToolResult(
        success=True,
        tool_name="screen_recording",
        message=f"Screening: {len(alarms)} alarm, {len(alerts)} alert sensor(s)",
        data={
            "alarm_sensors": alarms,
            "alert_sensors": alerts,
            "sensors": {
                sid: {
                    "rms": row.rms,
                    "baseline": row.baseline_rms,
                    "ratio": row.ratio_to_baseline,
                    "status": row.status.value,
                }
                for sid, row in case.screening.sensors.items()
            },
        },
    )


def tool_run_analysis(
    case: CaseState,
    knowledge: KnowledgeStore,
    *,
    sensor_id: str,
    tool_id: str,
) -> ToolResult:
    if case.bundle is None:
        return ToolResult(False, "run_analysis", error="Recording not loaded")
    if sensor_id not in SENSOR_IDS:
        return ToolResult(False, "run_analysis", error=f"Invalid sensor: {sensor_id}")

    result = run_analysis_tool(tool_id, sensor_id, case.bundle, knowledge)
    case.analysis_results.append(result)

    return ToolResult(
        success=True,
        tool_name="run_analysis",
        message=f"Ran {tool_id} on {sensor_id}",
        data={
            "sensor_id": sensor_id,
            "tool_id": tool_id,
            "metrics": result.metrics,
            "metadata": result.metadata,
        },
    )


def tool_query_knowledge(
    knowledge: KnowledgeStore,
    case: CaseState,
    *,
    query: str,
    sensor_id: str | None = None,
    failure_mode_id: str | None = None,
    stage_id: str | None = None,
) -> ToolResult:
    hss_rpm = case.bundle.hss_rpm if case.bundle else 1800.0
    data: dict[str, Any] = {}

    try:
        if query == "gmf_for_sensor":
            if not sensor_id:
                raise ValueError("sensor_id required")
            data["gmf"] = [
                {"stage": s, "hz": hz}
                for s, hz in knowledge.get_gmf_for_sensor(sensor_id, hss_rpm)
            ]
        elif query == "bearings_for_sensor":
            if not sensor_id:
                raise ValueError("sensor_id required")
            data["bearing_ids"] = knowledge.get_bearings_for_sensor(sensor_id)
        elif query == "failure_mode":
            if not failure_mode_id:
                raise ValueError("failure_mode_id required")
            data["failure_mode"] = knowledge.get_failure_mode(failure_mode_id)
        elif query == "damage_guidance":
            hist = knowledge.raw("gearbox_damage_history.json")
            key = stage_id or "high_speed_stage_abnormal"
            guidance_key = (
                key
                if key.endswith("_abnormal")
                else f"{key}_abnormal"
            )
            data["guidance"] = hist.get("reasoning_guidance", {}).get(
                guidance_key,
                hist.get("reasoning_guidance", {}),
            )
            data["analyst_note"] = hist.get("analyst_note", "")
        elif query == "tool_catalog":
            data["tools"] = list(
                knowledge.raw("analysis_tool_catalog.json")["tools"].keys()
            )
        elif query == "sensor_stage":
            if not sensor_id:
                raise ValueError("sensor_id required")
            data["stage"] = knowledge.get_sensor_stage(sensor_id)
        else:
            raise ValueError(f"Unknown query type: {query}")
    except (KeyError, ValueError) as exc:
        return ToolResult(False, "query_knowledge", error=str(exc))

    return ToolResult(
        success=True,
        tool_name="query_knowledge",
        message=f"Knowledge query: {query}",
        data=data,
    )


def tool_collect_evidence(
    case: CaseState,
    baselines: BaselineStore,
    knowledge: KnowledgeStore,
) -> ToolResult:
    if case.bundle is None or case.screening is None:
        return ToolResult(False, "collect_evidence", error="Need screening first")

    case.evidence = collect_evidence(
        case.screening,
        case.analysis_results,
        baselines,
        knowledge,
        bundle=case.bundle,
    )
    ids = [item.evidence_id for item in case.evidence.items]

    return ToolResult(
        success=True,
        tool_name="collect_evidence",
        message=f"Collected {len(ids)} evidence items",
        evidence_ids=ids,
        data={"count": len(ids)},
    )


def tool_evaluate_hypotheses(
    case: CaseState,
    knowledge: KnowledgeStore,
) -> ToolResult:
    if case.evidence is None:
        return ToolResult(False, "evaluate_hypotheses", error="Need evidence first")

    case.hypotheses = evaluate_hypotheses(
        case.evidence, knowledge, case.screening
    )
    top = case.hypotheses[0] if case.hypotheses else None

    return ToolResult(
        success=True,
        tool_name="evaluate_hypotheses",
        message=f"Ranked {len(case.hypotheses)} hypotheses"
        + (f"; top: {top.failure_mode_name} ({top.score:.2f})" if top else ""),
        data={
            "hypotheses": [
                {
                    "failure_mode": h.failure_mode_name,
                    "component": h.component,
                    "confidence": h.confidence,
                    "score": round(h.score, 3),
                    "evidence_ids": h.evidence_ids,
                }
                for h in case.hypotheses[:5]
            ]
        },
        evidence_ids=top.evidence_ids if top else [],
    )


def tool_list_available_analyses(
    case: CaseState,
    knowledge: KnowledgeStore,
    *,
    sensor_id: str,
) -> ToolResult:
    if case.screening is None:
        return ToolResult(False, "list_available_analyses", error="Need screening first")

    row = case.screening.sensors.get(sensor_id)
    if row is None:
        return ToolResult(False, "list_available_analyses", error=f"Unknown sensor {sensor_id}")

    tools: list[str] = ["rms", "fft", "kurtosis"]
    if row.status in (EvidenceStatus.ALERT, EvidenceStatus.ALARM):
        tools.extend(["band_energy", "gear_mesh_frequency"])
    if row.status == EvidenceStatus.ALARM:
        tools.append("sideband_analysis")
    if is_bearing_sensor(sensor_id, knowledge) and row.status in (
        EvidenceStatus.ALERT,
        EvidenceStatus.ALARM,
    ):
        tools.extend(["envelope_analysis", "bearing_frequencies"])
    if sensor_id == "AN7" and row.status == EvidenceStatus.ALARM:
        tools.append("sideband_analysis")
    if is_gear_mesh_sensor(sensor_id, knowledge):
        _ = GMF_BAND_BY_SENSOR.get(sensor_id)

    return ToolResult(
        success=True,
        tool_name="list_available_analyses",
        message=f"Suggested analyses for {sensor_id} ({row.status.value})",
        data={"sensor_id": sensor_id, "status": row.status.value, "tools": sorted(set(tools))},
    )


def tool_compare_trend(
    case: CaseState,
    knowledge: KnowledgeStore,
    baselines: BaselineStore,
    *,
    sensor_ids: list[str] | None = None,
    mat_files: list[str] | None = None,
    metric: str = "rms",
) -> ToolResult:
    if case.primary_recording is None:
        return ToolResult(False, "compare_trend", error="No primary recording")

    if sensor_ids is None and case.screening is not None:
        focus = set(case.screening.alarm_sensors + case.screening.alert_sensors)
        focus.add("AN6")
        sensor_ids = sorted(focus)

    paths = [Path(p) for p in mat_files] if mat_files else None

    try:
        comparison = compare_recording_trends(
            case.primary_recording,
            knowledge,
            baselines,
            sensor_ids=sensor_ids,
            mat_files=paths,
            metric=metric,
        )
    except (FileNotFoundError, ValueError) as exc:
        return ToolResult(False, "compare_trend", error=str(exc))

    summary = comparison.to_dict()
    case.trend_summary = summary

    for note in comparison.notes:
        if note not in case.notes:
            case.notes.append(note)

    rising = [
        sid
        for sid, row in summary.get("sensors", {}).items()
        if row.get("monotonic_rising") or row.get("status") in ("alert", "alarm")
    ]
    if rising:
        question = (
            f"Rising RMS trend on {', '.join(rising)} across recordings — "
            "confirm with band/GMF analysis?"
        )
        if question not in case.open_questions:
            case.open_questions.append(question)
        for sid in rising:
            if sid not in case.focus_sensors:
                case.focus_sensors.append(sid)

    alert_sensors = [
        sid
        for sid, row in summary.get("sensors", {}).items()
        if row.get("status") in ("alert", "alarm")
    ]
    message = (
        f"Trend across {summary.get('recording_count', 0)} recordings; "
        f"rising: {', '.join(rising) or 'none'}; alert: {', '.join(alert_sensors) or 'none'}"
    )

    return ToolResult(
        success=True,
        tool_name="compare_trend",
        message=message,
        data=summary,
    )

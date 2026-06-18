"""Serialize CaseState for case_store persistence."""

from __future__ import annotations

from dataclasses import asdict
from pathlib import Path
from typing import Any

from src.gearbox_analyst.domain.case import AgentAction, CaseState, InvestigationStatus


def case_to_dict(case: CaseState) -> dict[str, Any]:
    """JSON-safe dict — omits numpy bundle, keeps audit trail."""
    return {
        "case_id": case.case_id,
        "created_at": case.created_at,
        "recording_paths": [str(p) for p in case.recording_paths],
        "planner_mode": case.planner_mode,
        "status": case.status.value,
        "focus_sensors": case.focus_sensors,
        "open_questions": case.open_questions,
        "notes": case.notes,
        "knowledge_version": case.knowledge_version,
        "trend_summary": case.trend_summary,
        "screening_summary": _screening_summary(case),
        "hypotheses": [asdict(h) for h in case.hypotheses],
        "actions": [_action_to_dict(a) for a in case.actions],
        "evidence_ids": [item.evidence_id for item in case.evidence.items]
        if case.evidence
        else [],
    }


def _screening_summary(case: CaseState) -> dict[str, Any] | None:
    if not case.screening:
        return None
    return {
        "alarm_sensors": case.screening.alarm_sensors,
        "alert_sensors": case.screening.alert_sensors,
        "sensors": {
            sid: {
                "rms": row.rms,
                "baseline_rms": row.baseline_rms,
                "ratio": row.ratio_to_baseline,
                "status": row.status.value,
            }
            for sid, row in case.screening.sensors.items()
        },
    }


def _action_to_dict(action: AgentAction) -> dict[str, Any]:
    return {
        "step": action.step,
        "timestamp": action.timestamp,
        "planner_mode": action.planner_mode,
        "tool": action.tool_call.tool_name,
        "arguments": action.tool_call.arguments,
        "rationale": action.tool_call.rationale,
        "success": action.result.success,
        "message": action.result.message,
        "error": action.result.error,
        "evidence_ids": action.result.evidence_ids,
    }


def case_from_paths(
    recording: Path,
    *,
    case_id: str | None = None,
    planner_mode: str = "heuristic",
    extra_recordings: list[Path] | None = None,
) -> CaseState:
    paths = [recording.resolve()]
    if extra_recordings:
        paths.extend(p.resolve() for p in extra_recordings)
    case = CaseState(
        case_id=case_id or CaseState().case_id,
        recording_paths=paths,
        planner_mode=planner_mode,
        status=InvestigationStatus.INVESTIGATING,
    )
    return case

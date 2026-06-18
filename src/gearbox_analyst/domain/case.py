"""Working memory for one vibration investigation."""

from __future__ import annotations

import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from pathlib import Path
from typing import Any

from src.gearbox_analyst.domain.models import AnalysisResult, Hypothesis, SignalBundle
from src.gearbox_analyst.capabilities.diagnostics.execution import AnalysisPlan
from src.gearbox_analyst.capabilities.screening.screening import ScreeningResult
from src.gearbox_analyst.capabilities.reasoning.evidence import EvidenceBundle


class InvestigationStatus(str, Enum):
    PENDING = "pending"
    INVESTIGATING = "investigating"
    CONCLUDED = "concluded"
    ESCALATED = "escalated"
    FAILED = "failed"


@dataclass(frozen=True)
class ToolCall:
    """One tool invocation proposed by the planner."""

    tool_name: str
    arguments: dict[str, Any] = field(default_factory=dict)
    rationale: str = ""


@dataclass
class ToolResult:
    """Outcome of executing a tool."""

    success: bool
    tool_name: str
    data: dict[str, Any] = field(default_factory=dict)
    evidence_ids: list[str] = field(default_factory=list)
    message: str = ""
    error: str | None = None


@dataclass
class AgentAction:
    """Audit log entry for one orchestrator turn."""

    step: int
    timestamp: str
    tool_call: ToolCall
    result: ToolResult
    planner_mode: str = "heuristic"


@dataclass
class CaseState:
    """
    Mutable investigation state — the single object the orchestrator reads/writes.

    Runtime objects (bundle, screening) are excluded from JSON persistence.
    """

    case_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    created_at: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )
    recording_paths: list[Path] = field(default_factory=list)
    planner_mode: str = "heuristic"
    status: InvestigationStatus = InvestigationStatus.PENDING
    focus_sensors: list[str] = field(default_factory=list)
    open_questions: list[str] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)

    # Runtime — populated by tools
    bundle: SignalBundle | None = None
    screening: ScreeningResult | None = None
    plan: AnalysisPlan | None = None
    analysis_results: list[AnalysisResult] = field(default_factory=list)
    evidence: EvidenceBundle | None = None
    hypotheses: list[Hypothesis] = field(default_factory=list)
    trend_summary: dict[str, Any] | None = None
    report_path: Path | None = None
    knowledge_version: str | None = None
    actions: list[AgentAction] = field(default_factory=list)

    @property
    def primary_recording(self) -> Path | None:
        return self.recording_paths[0] if self.recording_paths else None

    @property
    def step_count(self) -> int:
        return len(self.actions)

    def summary_for_planner(self) -> dict[str, Any]:
        """Compact state snapshot for planner / LLM context."""
        executed = {(a.tool_call.tool_name, _action_key(a)) for a in self.actions}
        return {
            "case_id": self.case_id,
            "status": self.status.value,
            "recording": str(self.primary_recording) if self.primary_recording else None,
            "condition": self.bundle.condition.value if self.bundle else None,
            "hss_rpm": self.bundle.hss_rpm if self.bundle else None,
            "step_count": self.step_count,
            "alarm_sensors": self.screening.alarm_sensors if self.screening else [],
            "alert_sensors": self.screening.alert_sensors if self.screening else [],
            "focus_sensors": self.focus_sensors,
            "open_questions": self.open_questions,
            "top_hypothesis": _hypothesis_summary(self.hypotheses[0])
            if self.hypotheses
            else None,
            "executed_tools": sorted(f"{n}:{k}" for n, k in executed),
            "evidence_count": len(self.evidence.items) if self.evidence else 0,
            "trend_summary": _trend_planner_hint(self.trend_summary),
        }


def _action_key(action: AgentAction) -> str:
    args = action.tool_call.arguments
    parts: list[str] = []
    for key in ("sensor_id", "tool_id", "query", "mat_file"):
        val = args.get(key)
        if val:
            parts.append(str(val))
    sensor_ids = args.get("sensor_ids")
    if sensor_ids:
        parts.append(",".join(sensor_ids) if isinstance(sensor_ids, list) else str(sensor_ids))
    return "|".join(parts)


def _trend_planner_hint(trend: dict[str, Any] | None) -> dict[str, Any] | None:
    if not trend:
        return None
    sensors = trend.get("sensors", {})
    rising = [
        sid
        for sid, row in sensors.items()
        if row.get("monotonic_rising") or row.get("status") in ("alert", "alarm", "watch")
    ]
    return {
        "recording_count": trend.get("recording_count"),
        "rising_sensors": rising,
        "notes": trend.get("notes", [])[:3],
    }


def _hypothesis_summary(h: Hypothesis) -> dict[str, Any]:
    return {
        "failure_mode": h.failure_mode_name,
        "component": h.component,
        "confidence": h.confidence,
        "score": round(h.score, 3),
        "evidence_ids": h.evidence_ids,
    }

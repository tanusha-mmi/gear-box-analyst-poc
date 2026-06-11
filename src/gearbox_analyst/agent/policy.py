"""Guardrails for tool calls and investigation limits."""

from __future__ import annotations

from dataclasses import dataclass

from src.gearbox_analyst.domain.case import CaseState, ToolCall
from src.gearbox_analyst.domain.constants import SENSOR_IDS

MAX_STEPS = 22
ALLOWED_TOOLS = frozenset(
    {
        "load_recording",
        "screen_recording",
        "run_analysis",
        "query_knowledge",
        "collect_evidence",
        "evaluate_hypotheses",
        "list_available_analyses",
        "compare_trend",
    }
)
ALLOWED_ANALYSIS_TOOLS = frozenset(
    {
        "rms",
        "kurtosis",
        "fft",
        "band_energy",
        "gear_mesh_frequency",
        "sideband_analysis",
        "envelope_analysis",
        "bearing_frequencies",
        "shaft_frequency",
    }
)


@dataclass
class PolicyDecision:
    allowed: bool
    reason: str = ""


class Policy:
    """Validate tool calls before execution."""

    def __init__(self, max_steps: int = MAX_STEPS) -> None:
        self.max_steps = max_steps

    def check_tool_call(self, case: CaseState, call: ToolCall) -> PolicyDecision:
        if case.step_count >= self.max_steps:
            return PolicyDecision(False, f"Max steps ({self.max_steps}) reached")

        if call.tool_name not in ALLOWED_TOOLS:
            return PolicyDecision(False, f"Tool not allowed: {call.tool_name}")

        if call.tool_name == "run_analysis":
            sensor_id = call.arguments.get("sensor_id", "")
            tool_id = call.arguments.get("tool_id", "")
            if sensor_id not in SENSOR_IDS:
                return PolicyDecision(False, f"Invalid sensor_id: {sensor_id}")
            if tool_id not in ALLOWED_ANALYSIS_TOOLS:
                return PolicyDecision(False, f"Invalid tool_id: {tool_id}")

        if call.tool_name == "list_available_analyses":
            sensor_id = call.arguments.get("sensor_id", "")
            if sensor_id not in SENSOR_IDS:
                return PolicyDecision(False, f"Invalid sensor_id: {sensor_id}")

        if call.tool_name == "compare_trend":
            sensor_ids = call.arguments.get("sensor_ids")
            if sensor_ids is not None:
                invalid = [sid for sid in sensor_ids if sid not in SENSOR_IDS]
                if invalid:
                    return PolicyDecision(False, f"Invalid sensor_ids: {invalid}")

        return PolicyDecision(True)

    def should_conclude(self, case: CaseState) -> bool:
        if not case.hypotheses:
            return False
        top = case.hypotheses[0]
        runner_up = case.hypotheses[1].score if len(case.hypotheses) > 1 else 0.0
        if top.score >= 0.75 and top.score >= 2 * runner_up:
            return True
        if case.evidence and case.step_count >= 8 and top.score >= 0.55:
            return True
        return False

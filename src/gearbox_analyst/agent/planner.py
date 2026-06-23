"""Planners propose the next tool call from CaseState."""

from __future__ import annotations

import json
from abc import ABC, abstractmethod

from src.gearbox_analyst.domain.case import CaseState, ToolCall
from src.gearbox_analyst.domain.models import EvidenceStatus, GearboxCondition
from src.gearbox_analyst.infrastructure.loaders.knowledge import KnowledgeStore
from src.gearbox_analyst.capabilities.diagnostics.execution import is_bearing_sensor

# Priority order for first-pass deep dives on alarm sensors
ALARM_PRIORITY: list[tuple[str, str, str]] = [
    ("AN9", "envelope_analysis", "HS downwind bearing — highest RMS ratio"),
    ("AN9", "bearing_frequencies", "Confirm BPFI/BPFO on AN9"),
    ("AN7", "sideband_analysis", "HSS SER for scuffing even when AN7 RMS borderline"),
    ("AN8", "envelope_analysis", "HS upwind bearing check"),
    ("AN3", "band_energy", "Planetary GMF band on ring gear"),
    ("AN10", "band_energy", "Planetary carrier GMF"),
    ("AN5", "fft", "LS shaft spectral overview"),
]


def _executed(case: CaseState, tool_name: str, **key_args: str) -> bool:
    for action in case.actions:
        if action.tool_call.tool_name != tool_name:
            continue
        if all(action.tool_call.arguments.get(k) == v for k, v in key_args.items()):
            return True
    return False


def _analysis_count(case: CaseState) -> int:
    return sum(1 for a in case.actions if a.tool_call.tool_name == "run_analysis")


class Planner(ABC):
    @abstractmethod
    def next_action(self, case: CaseState) -> ToolCall | None:
        """Return next tool call, or None if investigation should conclude."""


class HeuristicPlanner(Planner):
    """
    Phased rule-based planner:

    1. Load + screen
    2. Priority deep-dives on highest-value sensor/tool pairs
    3. Synthesize evidence + hypotheses
    4. Optional extra analyses only if hypotheses are weak
    """

    def __init__(self, knowledge: KnowledgeStore) -> None:
        self._knowledge = knowledge

    def next_action(self, case: CaseState) -> ToolCall | None:
        if case.bundle is None:
            return ToolCall("load_recording", {}, "Initialize: load vibration recording")

        if case.screening is None:
            return ToolCall(
                "screen_recording",
                {},
                "First pass: compare RMS to healthy baselines",
            )

        # Phase 2: priority analyses (skip sensors not in alarm/alert unless proactive)
        if case.evidence is None:
            priority = self._next_priority_analysis(case)
            if priority is not None:
                return priority

            proactive = self._proactive_ims_check(case)
            if proactive is not None:
                return proactive

            if _analysis_count(case) > 0 or case.screening.alarm_sensors:
                return ToolCall(
                    "collect_evidence",
                    {},
                    "Synthesize numbered evidence from analyses",
                )

        # Phase 3: hypotheses (run once even if zero rules match)
        if case.evidence is not None and not _executed(case, "evaluate_hypotheses"):
            return ToolCall(
                "evaluate_hypotheses",
                {},
                "Score failure hypotheses against rules",
            )

        # Phase 4: weak hypothesis — extra bearing/gear checks
        if case.hypotheses and case.hypotheses[0].score < 0.55:
            extra = self._extra_analysis(case)
            if extra is not None:
                return extra
            return ToolCall(
                "collect_evidence",
                {},
                "Re-collect evidence after supplementary analyses",
            )

        return None

    def _next_priority_analysis(self, case: CaseState) -> ToolCall | None:
        assert case.screening is not None
        alarm_alert = set(case.screening.alarm_sensors + case.screening.alert_sensors)

        for sensor_id, tool_id, rationale in ALARM_PRIORITY:
            if case.focus_sensors and sensor_id not in case.focus_sensors:
                continue
            row = case.screening.sensors.get(sensor_id)
            if row is None:
                continue
            # AN7 sideband: run when any HSS sensor (AN7-AN9) is elevated
            if sensor_id == "AN7" and tool_id == "sideband_analysis":
                hss_elevated = any(
                    s in alarm_alert for s in ("AN7", "AN8", "AN9")
                )
                if not hss_elevated:
                    continue
            elif row.status not in (EvidenceStatus.ALERT, EvidenceStatus.ALARM):
                continue
            if _executed(case, "run_analysis", sensor_id=sensor_id, tool_id=tool_id):
                continue
            return ToolCall(
                "run_analysis",
                {"sensor_id": sensor_id, "tool_id": tool_id},
                rationale,
            )

        # Remaining alarm sensors: one fft each
        for sensor_id in case.screening.alarm_sensors:
            if case.focus_sensors and sensor_id not in case.focus_sensors:
                continue
            if _executed(case, "run_analysis", sensor_id=sensor_id, tool_id="fft"):
                continue
            if is_bearing_sensor(sensor_id, self._knowledge):
                if not _executed(
                    case, "run_analysis", sensor_id=sensor_id, tool_id="envelope_analysis"
                ):
                    return ToolCall(
                        "run_analysis",
                        {"sensor_id": sensor_id, "tool_id": "envelope_analysis"},
                        f"Bearing sensor {sensor_id} — envelope",
                    )
            return ToolCall(
                "run_analysis",
                {"sensor_id": sensor_id, "tool_id": "fft"},
                f"Alarm on {sensor_id} — spectral overview",
            )

        return None

    def _proactive_ims_check(self, case: CaseState) -> ToolCall | None:
        assert case.screening is not None
        an6 = case.screening.sensors.get("AN6")
        if an6 is None:
            return None

        damaged = case.bundle and case.bundle.condition == GearboxCondition.DAMAGED
        ims_ambiguous = damaged and an6.status == EvidenceStatus.NORMAL

        if ims_ambiguous and not _executed(case, "compare_trend"):
            return ToolCall(
                "compare_trend",
                {"sensor_ids": ["AN4", "AN6"]},
                "AN6 normal on damaged gearbox — compare RMS trend across sibling recordings",
            )

        if case.trend_summary:
            an6_trend = case.trend_summary.get("sensors", {}).get("AN6", {})
            if an6_trend.get("monotonic_rising") or an6_trend.get("status") in (
                "alert",
                "alarm",
                "watch",
            ):
                if not _executed(
                    case, "run_analysis", sensor_id="AN6", tool_id="band_energy"
                ):
                    return ToolCall(
                        "run_analysis",
                        {"sensor_id": "AN6", "tool_id": "band_energy"},
                        "AN6 rising trend — IMS GMF band check",
                    )

        if an6.status != EvidenceStatus.NORMAL:
            return None

        if not _executed(case, "query_knowledge", query="damage_guidance"):
            return ToolCall(
                "query_knowledge",
                {"query": "damage_guidance", "stage_id": "intermediate_speed_stage"},
                "AN6 normal — IMS damage may be weak in vibration (NREL note)",
            )
        if not _executed(case, "run_analysis", sensor_id="AN6", tool_id="band_energy"):
            return ToolCall(
                "run_analysis",
                {"sensor_id": "AN6", "tool_id": "band_energy"},
                "Proactive IMS GMF band check",
            )
        return None

    def _extra_analysis(self, case: CaseState) -> ToolCall | None:
        assert case.screening is not None
        for sensor_id in ("AN4", "AN6", "AN10"):
            row = case.screening.sensors.get(sensor_id)
            if row and row.status in (EvidenceStatus.ALERT, EvidenceStatus.ALARM):
                if not _executed(
                    case, "run_analysis", sensor_id=sensor_id, tool_id="gear_mesh_frequency"
                ):
                    return ToolCall(
                        "run_analysis",
                        {"sensor_id": sensor_id, "tool_id": "gear_mesh_frequency"},
                        f"Supplementary GMF check on {sensor_id}",
                    )
        return None


class LLMPlanner(Planner):
    """OpenAI function-calling planner — requires API key."""

    def __init__(self, knowledge: KnowledgeStore) -> None:
        from src.gearbox_analyst.infrastructure.llm.client import LLMClient

        self._fallback = HeuristicPlanner(knowledge)
        self._client = LLMClient()

    def next_action(self, case: CaseState) -> ToolCall | None:
        if not self._client.available:
            return self._fallback.next_action(case)

        system = (
            "You are a wind turbine gearbox vibration analyst agent. "
            "Propose exactly ONE next tool call. Use only provided tools. "
            "After sufficient analyses, call collect_evidence then evaluate_hypotheses."
        )
        call = self._client.propose_tool_call(
            system, json.dumps(case.summary_for_planner(), indent=2)
        )
        return call if call is not None else self._fallback.next_action(case)


def get_planner(mode: str, knowledge: KnowledgeStore) -> Planner:
    planner, _ = resolve_planner(mode, knowledge)
    return planner


def resolve_planner(
    mode: str,
    knowledge: KnowledgeStore,
) -> tuple[Planner, str | None]:
    """
    Return planner instance and optional gate fallback note.

    LLM mode requires a passing ``reports/planner_gate.json`` unless
    ``ANALYST_FORCE_LLM=1`` is set.
    """
    if mode == "llm":
        from src.gearbox_analyst.capabilities.evaluation.planner_gate import (
            llm_planner_approved,
        )

        approved, reason = llm_planner_approved()
        if not approved:
            return HeuristicPlanner(knowledge), f"LLM planner gated: {reason}"
        return LLMPlanner(knowledge), None
    if mode == "heuristic":
        return HeuristicPlanner(knowledge), None
    return HeuristicPlanner(knowledge), f"Unknown planner mode '{mode}', using heuristic"

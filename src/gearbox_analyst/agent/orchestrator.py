"""Investigation orchestrator — observe, plan, act, loop."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

from src.gearbox_analyst.agent.planner import Planner, resolve_planner
from src.gearbox_analyst.agent.planner import _executed
from src.gearbox_analyst.agent.policy import Policy
from src.gearbox_analyst.domain.case import (
    AgentAction,
    CaseState,
    InvestigationStatus,
    ToolCall,
)
from src.gearbox_analyst.domain.serialization import case_from_paths
from src.gearbox_analyst.infrastructure.persistence import CaseStore
from src.gearbox_analyst.capabilities.reports.agentic import write_investigation_report
from src.gearbox_analyst.infrastructure.observability.trace import (
    log_investigation_end,
    log_investigation_start,
    log_tool_call,
    timed_tool_call,
)
from src.gearbox_analyst.tools.registry import ToolRegistry, get_default_registry


class InvestigationOrchestrator:
    """Runs the agentic investigation loop."""

    def __init__(
        self,
        registry: ToolRegistry | None = None,
        policy: Policy | None = None,
        case_store: CaseStore | None = None,
    ) -> None:
        self.registry = registry or get_default_registry()
        self.policy = policy or Policy()
        self.case_store = case_store or CaseStore()
        self.planner: Planner | None = None

    def investigate(
        self,
        recording: Path,
        *,
        planner_mode: str = "heuristic",
        output_dir: Path | None = None,
        focus_sensors: list[str] | None = None,
        max_steps: int | None = None,
        persist: bool = True,
        narrate: bool = False,
        use_rag: bool = False,
    ) -> CaseState:
        if max_steps is not None:
            self.policy.max_steps = max_steps

        case = case_from_paths(recording, planner_mode=planner_mode)
        if focus_sensors:
            case.focus_sensors = focus_sensors

        self.planner, gate_note = resolve_planner(planner_mode, self.registry.knowledge)
        if gate_note:
            case.notes.append(gate_note)
            case.planner_mode = "heuristic"
        case.knowledge_version = self.registry.knowledge.knowledge_version
        case.status = InvestigationStatus.INVESTIGATING
        log_investigation_start(case, planner_mode=case.planner_mode)

        while case.status == InvestigationStatus.INVESTIGATING:
            if self.policy.should_conclude(case):
                case.status = InvestigationStatus.CONCLUDED
                case.notes.append("Concluded: hypothesis score threshold met")
                break

            if case.step_count >= self.policy.max_steps:
                self._finalize_without_hypotheses(case)
                case.notes.append(
                    f"Concluded: max steps ({self.policy.max_steps}) reached"
                )
                break

            assert self.planner is not None
            tool_call = self.planner.next_action(case)
            if tool_call is None:
                case.status = InvestigationStatus.CONCLUDED
                if case.evidence is not None and not _executed(case, "evaluate_hypotheses"):
                    self._finalize_without_hypotheses(case)
                else:
                    case.notes.append("Concluded: planner has no further actions")
                break

            decision = self.policy.check_tool_call(case, tool_call)
            if not decision.allowed:
                case.notes.append(f"Policy blocked: {decision.reason}")
                case.status = InvestigationStatus.CONCLUDED
                break

            with timed_tool_call() as timing:
                result = self.registry.execute(case, tool_call)
            step = case.step_count + 1
            action = AgentAction(
                step=step,
                timestamp=datetime.now(timezone.utc).isoformat(),
                tool_call=tool_call,
                result=result,
                planner_mode=planner_mode,
            )
            case.actions.append(action)
            log_tool_call(
                case,
                step=step,
                tool_call=tool_call,
                result=result,
                duration_ms=timing[0] if timing else 0.0,
                planner_mode=case.planner_mode,
            )

            if not result.success:
                case.status = InvestigationStatus.FAILED
                case.notes.append(f"Tool failed: {result.error}")
                break

        log_investigation_end(case)

        if persist:
            self.case_store.save(case)
        if output_dir is not None:
            case.report_path = write_investigation_report(
                case,
                output_dir,
                knowledge=self.registry.knowledge,
                narrate=narrate,
                use_rag=use_rag,
            )
        return case

    def _finalize_without_hypotheses(self, case: CaseState) -> None:
        if case.evidence is None and case.analysis_results:
            call = ToolCall("collect_evidence", {})
            result = self.registry.execute(case, call)
            case.actions.append(
                AgentAction(
                    step=case.step_count + 1,
                    timestamp=datetime.now(timezone.utc).isoformat(),
                    tool_call=call,
                    result=result,
                    planner_mode=case.planner_mode,
                )
            )
        if case.evidence is not None and not _executed(case, "evaluate_hypotheses"):
            call = ToolCall("evaluate_hypotheses", {})
            result = self.registry.execute(case, call)
            case.actions.append(
                AgentAction(
                    step=case.step_count + 1,
                    timestamp=datetime.now(timezone.utc).isoformat(),
                    tool_call=call,
                    result=result,
                    planner_mode=case.planner_mode,
                )
            )
        case.status = InvestigationStatus.CONCLUDED
        case.notes.append("Concluded: forced evidence/hypothesis synthesis")


def investigate(
    recording: Path,
    *,
    planner_mode: str = "heuristic",
    output_dir: Path | None = None,
    **kwargs: object,
) -> CaseState:
    """Convenience entry point."""
    orch = InvestigationOrchestrator()
    allowed = ("focus_sensors", "max_steps", "persist", "narrate", "use_rag")
    return orch.investigate(
        recording,
        planner_mode=planner_mode,
        output_dir=output_dir,
        **{k: v for k, v in kwargs.items() if k in allowed},
    )

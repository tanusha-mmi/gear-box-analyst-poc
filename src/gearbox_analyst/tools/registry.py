"""Tool registry — dispatch tool calls against CaseState."""

from __future__ import annotations

from typing import Callable

from src.gearbox_analyst.domain.case import CaseState, ToolCall, ToolResult
from src.gearbox_analyst.tools import implementations as impl
from src.gearbox_analyst.tools.schemas import TOOL_DEFINITIONS, ToolDefinition
from src.gearbox_analyst.infrastructure.loaders import load_baselines, load_knowledge
from src.gearbox_analyst.infrastructure.loaders.baseline_store import BaselineStore
from src.gearbox_analyst.infrastructure.loaders.knowledge import KnowledgeStore

ToolHandler = Callable[[CaseState, ToolCall], ToolResult]


class ToolRegistry:
    """Maps tool names to handlers; shared knowledge and baselines."""

    def __init__(
        self,
        knowledge: KnowledgeStore | None = None,
        baselines: BaselineStore | None = None,
    ) -> None:
        self.knowledge = knowledge or load_knowledge()
        self.baselines = baselines or load_baselines()
        self._handlers: dict[str, ToolHandler] = {
            "load_recording": self._load_recording,
            "screen_recording": self._screen_recording,
            "run_analysis": self._run_analysis,
            "query_knowledge": self._query_knowledge,
            "collect_evidence": self._collect_evidence,
            "evaluate_hypotheses": self._evaluate_hypotheses,
            "list_available_analyses": self._list_available_analyses,
            "compare_trend": self._compare_trend,
        }

    @property
    def definitions(self) -> list[ToolDefinition]:
        return TOOL_DEFINITIONS

    def list_tools(self) -> list[str]:
        return sorted(self._handlers.keys())

    def execute(self, case: CaseState, call: ToolCall) -> ToolResult:
        handler = self._handlers.get(call.tool_name)
        if handler is None:
            return ToolResult(
                success=False,
                tool_name=call.tool_name,
                error=f"Unknown tool: {call.tool_name}",
            )
        return handler(case, call)

    def _load_recording(self, case: CaseState, call: ToolCall) -> ToolResult:
        return impl.tool_load_recording(
            case,
            self.knowledge,
            mat_file=call.arguments.get("mat_file"),
        )

    def _screen_recording(self, case: CaseState, call: ToolCall) -> ToolResult:
        _ = call
        return impl.tool_screen_recording(case, self.baselines, self.knowledge)

    def _run_analysis(self, case: CaseState, call: ToolCall) -> ToolResult:
        return impl.tool_run_analysis(
            case,
            self.knowledge,
            sensor_id=call.arguments.get("sensor_id", ""),
            tool_id=call.arguments.get("tool_id", ""),
        )

    def _query_knowledge(self, case: CaseState, call: ToolCall) -> ToolResult:
        return impl.tool_query_knowledge(
            self.knowledge,
            case,
            query=call.arguments.get("query", ""),
            sensor_id=call.arguments.get("sensor_id"),
            failure_mode_id=call.arguments.get("failure_mode_id"),
            stage_id=call.arguments.get("stage_id"),
        )

    def _collect_evidence(self, case: CaseState, call: ToolCall) -> ToolResult:
        _ = call
        return impl.tool_collect_evidence(case, self.baselines, self.knowledge)

    def _evaluate_hypotheses(self, case: CaseState, call: ToolCall) -> ToolResult:
        _ = call
        return impl.tool_evaluate_hypotheses(case, self.knowledge)

    def _list_available_analyses(self, case: CaseState, call: ToolCall) -> ToolResult:
        return impl.tool_list_available_analyses(
            case,
            self.knowledge,
            sensor_id=call.arguments.get("sensor_id", ""),
        )

    def _compare_trend(self, case: CaseState, call: ToolCall) -> ToolResult:
        return impl.tool_compare_trend(
            case,
            self.knowledge,
            self.baselines,
            sensor_ids=call.arguments.get("sensor_ids"),
            mat_files=call.arguments.get("mat_files"),
            metric=call.arguments.get("metric", "rms"),
        )


_default_registry: ToolRegistry | None = None


def get_default_registry() -> ToolRegistry:
    global _default_registry
    if _default_registry is None:
        _default_registry = ToolRegistry()
    return _default_registry

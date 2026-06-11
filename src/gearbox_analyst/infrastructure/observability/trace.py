"""Structured JSON logs for orchestrator tool calls."""

from __future__ import annotations

import json
import logging
import os
import sys
import time
from contextlib import contextmanager
from typing import Any, Iterator

from src.gearbox_analyst.domain.case import CaseState, ToolCall, ToolResult

LOGGER_NAME = "gearbox_analyst.investigation"


def trace_enabled() -> bool:
    return os.environ.get("ANALYST_TRACE", "").strip().lower() in ("1", "true", "yes")


def configure_investigation_logging(*, enabled: bool | None = None) -> None:
    """Attach a stderr JSON-line handler when tracing is on."""
    active = trace_enabled() if enabled is None else enabled
    logger = logging.getLogger(LOGGER_NAME)
    logger.handlers.clear()
    logger.setLevel(logging.INFO if active else logging.WARNING)
    if active:
        handler = logging.StreamHandler(sys.stderr)
        handler.setFormatter(logging.Formatter("%(message)s"))
        logger.addHandler(handler)
        logger.propagate = False


def _emit(event: str, payload: dict[str, Any]) -> None:
    if not trace_enabled():
        return
    record = {"event": event, **payload}
    logging.getLogger(LOGGER_NAME).info(json.dumps(record, default=str))


def log_investigation_start(case: CaseState, *, planner_mode: str) -> None:
    _emit(
        "investigation_start",
        {
            "case_id": case.case_id,
            "recording": str(case.primary_recording) if case.primary_recording else None,
            "planner_mode": planner_mode,
        },
    )


def log_investigation_end(case: CaseState) -> None:
    top = case.hypotheses[0] if case.hypotheses else None
    _emit(
        "investigation_end",
        {
            "case_id": case.case_id,
            "status": case.status.value,
            "steps": case.step_count,
            "top_failure_mode": top.failure_mode_name if top else None,
            "top_score": round(top.score, 3) if top else None,
        },
    )


def log_tool_call(
    case: CaseState,
    *,
    step: int,
    tool_call: ToolCall,
    result: ToolResult,
    duration_ms: float,
    planner_mode: str,
) -> None:
    _emit(
        "tool_call",
        {
            "case_id": case.case_id,
            "step": step,
            "tool": tool_call.tool_name,
            "arguments": tool_call.arguments,
            "rationale": tool_call.rationale,
            "success": result.success,
            "message": result.message,
            "error": result.error,
            "evidence_ids": result.evidence_ids,
            "duration_ms": round(duration_ms, 2),
            "planner_mode": planner_mode,
        },
    )


@contextmanager
def timed_tool_call() -> Iterator[list[float]]:
    """Yield a one-element list; append duration_ms after the block."""
    bucket: list[float] = []
    start = time.perf_counter()
    try:
        yield bucket
    finally:
        bucket.append((time.perf_counter() - start) * 1000.0)

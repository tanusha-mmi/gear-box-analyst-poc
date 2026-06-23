from __future__ import annotations

from typing import Any

__all__ = [
    "PipelineResult",
    "analyze_and_report",
    "run_pipeline",
    "write_investigation_report",
]


def __getattr__(name: str) -> Any:
    if name == "write_investigation_report":
        from src.gearbox_analyst.capabilities.reports.agentic import write_investigation_report

        return write_investigation_report
    if name in ("PipelineResult", "analyze_and_report", "run_pipeline"):
        from src.gearbox_analyst.capabilities.reports import deterministic

        return getattr(deterministic, name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

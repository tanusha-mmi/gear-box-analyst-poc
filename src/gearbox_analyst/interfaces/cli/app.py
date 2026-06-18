"""Unified CLI — routes agentic vs deterministic commands."""

from __future__ import annotations

import sys

from src.gearbox_analyst.infrastructure.env import load_project_env

load_project_env()

from src.gearbox_analyst.interfaces.cli.agentic import main as agentic_main
from src.gearbox_analyst.interfaces.cli.deterministic import main as deterministic_main
from src.gearbox_analyst.interfaces.cli.knowledge import main as knowledge_main

AGENTIC_COMMANDS = frozenset(
    {
        "investigate",
        "investigate-batch",
        "cases",
        "tools",
        "eval",
        "planner-gate",
        "knowledge",
    }
)


def main(argv: list[str] | None = None) -> int:
    from src.gearbox_analyst.infrastructure.observability.trace import (
        configure_investigation_logging,
    )

    configure_investigation_logging()
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] == "knowledge":
        return knowledge_main(argv[1:])
    if argv and argv[0] in AGENTIC_COMMANDS:
        return agentic_main(argv)
    return deterministic_main(argv)


def main_entry() -> None:
    """Console script entry point (pip install -e .)."""
    raise SystemExit(main())

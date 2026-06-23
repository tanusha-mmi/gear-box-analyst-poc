"""Progress logging for long-running knowledge compile (stdout, unbuffered)."""

from __future__ import annotations

import sys
import time
from contextlib import contextmanager
from typing import Iterator


def log_compile(message: str) -> None:
    """Print a compile status line immediately (Windows-safe ASCII)."""
    print(message, flush=True)


@contextmanager
def compile_step(label: str) -> Iterator[None]:
    """Log start/end of a compile step with elapsed time."""
    log_compile(f"  -> {label} ...")
    started = time.monotonic()
    try:
        yield
    except Exception:
        elapsed = time.monotonic() - started
        log_compile(f"  !! {label} failed after {elapsed:.1f}s")
        raise
    else:
        elapsed = time.monotonic() - started
        log_compile(f"  ok {label} ({elapsed:.1f}s)")


def log_compile_banner(
    *,
    inbox_count: int,
    bootstrap_graph: bool,
    dry_run: bool,
    limit: int | None,
) -> None:
    from src.gearbox_analyst.infrastructure.llm.config import resolve_llm_config

    cfg = resolve_llm_config()
    log_compile("Knowledge compile started")
    log_compile(f"  Provider:  {cfg.provider} ({'ready' if cfg.available else 'NOT configured'})")
    log_compile(f"  Model:     {cfg.model}")
    if "120b" in cfg.model.lower() or "70b" in cfg.model.lower():
        log_compile(
            "  Note:      Large models can take 5-15+ min per PDF on bootstrap. "
            "Consider ANALYST_LLM_MODEL=gpt-oss:20b for faster compile."
        )
    log_compile(f"  Inbox:     {inbox_count} file(s) pending")
    if bootstrap_graph:
        log_compile("  Mode:      bootstrap-graph (LLM builds graph + reasoning from sources)")
    elif dry_run:
        log_compile("  Mode:      dry-run (no LLM calls)")
    if limit:
        log_compile(f"  Limit:     first {limit} file(s) only")
    log_compile("")

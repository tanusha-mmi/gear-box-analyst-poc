"""Timestamped report filenames — never overwrite prior runs."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path


def format_report_timestamp(when: datetime | None = None) -> str:
    """Filesystem-safe, human-readable UTC timestamp (e.g. 2026-06-11_15-30-45)."""
    when = when or datetime.now(timezone.utc)
    return when.strftime("%Y-%m-%d_%H-%M-%S")


def build_report_path(
    output_dir: Path,
    stem: str,
    report_kind: str,
    *,
    when: datetime | None = None,
) -> Path:
    """
    Build a unique report path under ``output_dir``.

    Example: ``D1_agentic_report_2026-06-11_15-30-45.md``
    """
    ts = format_report_timestamp(when)
    return output_dir / f"{stem}_{report_kind}_{ts}.md"


def build_sensor_map_path(
    output_dir: Path,
    stem: str,
    *,
    when: datetime | None = None,
) -> Path:
    """PNG sensor map sharing the same timestamp as the paired report."""
    ts = format_report_timestamp(when)
    return output_dir / f"{stem}_sensor_map_{ts}.png"

"""Multi-recording trend analysis."""

from src.gearbox_analyst.capabilities.trend.compare import (
    TrendComparison,
    compare_recording_trends,
    discover_sibling_recordings,
)

__all__ = [
    "TrendComparison",
    "compare_recording_trends",
    "discover_sibling_recordings",
]

"""Shared data shapes passed between pipeline stages."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Any

import numpy as np


class GearboxCondition(str, Enum):
    """Whether a recording came from the healthy or damaged test gearbox."""

    HEALTHY = "healthy"
    DAMAGED = "damaged"
    UNKNOWN = "unknown"


class EvidenceStatus(str, Enum):
    """How a measured value compares to baseline or threshold."""

    NORMAL = "normal"
    ALERT = "alert"
    ALARM = "alarm"
    NOT_AVAILABLE = "not_available"


@dataclass(frozen=True)
class SignalBundle:
    """
    One minute of vibration data for all gearbox sensors.

    This is the object loaders/signal.py produces and every analysis stage consumes.
    """

    source_path: Path
    condition: GearboxCondition
    sample_rate_hz: float
    hss_rpm: float
    sensors: dict[str, np.ndarray]
    torque: np.ndarray | None = None
    speed_channel: np.ndarray | None = None

    def __post_init__(self) -> None:
        normalized = {
            sensor_id: np.asarray(waveform, dtype=float).ravel()
            for sensor_id, waveform in self.sensors.items()
        }
        object.__setattr__(self, "sensors", normalized)

    @property
    def duration_seconds(self) -> float:
        if not self.sensors:
            return 0.0
        first = next(iter(self.sensors.values()))
        return len(first) / self.sample_rate_hz


@dataclass
class AnalysisResult:
    """Output of a single analysis tool on one sensor."""

    tool_id: str
    sensor_id: str
    metrics: dict[str, float] = field(default_factory=dict)
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass
class Evidence:
    """Auditable fact used by the reasoning engine."""

    sensor_id: str
    metric: str
    value: float | None
    baseline: float | None = None
    threshold: float | None = None
    status: EvidenceStatus = EvidenceStatus.NOT_AVAILABLE
    tool_id: str = ""
    notes: str = ""
    source_id: str = ""  # Which document validates this metric
    line_start: int | None = None  # Document line number where metric is defined
    line_end: int | None = None  # Document line end (if range)


@dataclass
class Hypothesis:
    """Ranked failure hypothesis for the report."""

    failure_mode_id: str
    failure_mode_name: str
    component: str
    confidence: str
    score: float
    evidence_ids: list[str] = field(default_factory=list)
    recommended_actions: list[str] = field(default_factory=list)
    rule_id: str = ""
    matched_conditions: list[str] = field(default_factory=list)
    source_ids: list[str] = field(default_factory=list)
    reasoning_block: str = ""
    source_citations: list[dict[str, Any]] = field(default_factory=list)

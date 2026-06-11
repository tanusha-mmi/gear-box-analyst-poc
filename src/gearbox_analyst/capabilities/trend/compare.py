"""Compare vibration metrics across multiple recordings from the same asset."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import numpy as np

from src.gearbox_analyst.domain.constants import SENSOR_IDS
from src.gearbox_analyst.infrastructure.loaders.baseline_store import BaselineStore
from src.gearbox_analyst.infrastructure.loaders.knowledge import KnowledgeStore
from src.gearbox_analyst.infrastructure.loaders.signal import load_mat_signal

ALERT_DRIFT_RATIO = 1.15
ALARM_DRIFT_RATIO = 1.30


def _compute_rms(waveform: np.ndarray) -> float:
    x = np.asarray(waveform, dtype=float).ravel()
    return float(np.sqrt(np.mean(x**2)))


@dataclass
class SensorTrend:
    sensor_id: str
    metric: str
    recording_labels: list[str]
    values: list[float]
    baseline: float | None
    first_value: float
    last_value: float
    drift_ratio: float
    ratio_to_baseline: float | None
    monotonic_rising: bool
    status: str
    notes: str = ""


@dataclass
class TrendComparison:
    primary_recording: str
    recording_paths: list[str]
    recording_labels: list[str]
    sensors: dict[str, SensorTrend] = field(default_factory=dict)
    notes: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "primary_recording": self.primary_recording,
            "recording_count": len(self.recording_labels),
            "recording_labels": self.recording_labels,
            "sensors": {
                sid: {
                    "metric": t.metric,
                    "values": t.values,
                    "baseline": t.baseline,
                    "first_value": t.first_value,
                    "last_value": t.last_value,
                    "drift_ratio": round(t.drift_ratio, 4),
                    "ratio_to_baseline": round(t.ratio_to_baseline, 4)
                    if t.ratio_to_baseline is not None
                    else None,
                    "monotonic_rising": t.monotonic_rising,
                    "status": t.status,
                    "notes": t.notes,
                }
                for sid, t in self.sensors.items()
            },
            "notes": self.notes,
        }


def _recording_sort_key(path: Path) -> tuple[str, int]:
    match = re.search(r"(\d+)$", path.stem)
    number = int(match.group(1)) if match else 0
    return (path.stem.rstrip("0123456789"), number)


def discover_sibling_recordings(
    primary: Path,
    *,
    max_files: int = 10,
) -> list[Path]:
    """
    Find recordings in the same folder with the same letter prefix (e.g. D1–D10).

    Returns sorted paths including the primary file.
    """
    primary = primary.resolve()
    if not primary.exists():
        return []

    match = re.match(r"^([A-Za-z]+)", primary.stem)
    prefix = match.group(1) if match else primary.stem
    siblings = sorted(primary.parent.glob(f"{prefix}*.mat"), key=_recording_sort_key)
    if primary not in siblings:
        siblings = sorted([*siblings, primary], key=_recording_sort_key)
    return siblings[:max_files]


def _is_monotonic_rising(values: list[float], tolerance: float = 0.02) -> bool:
    if len(values) < 2:
        return False
    increases = 0
    for prev, curr in zip(values, values[1:]):
        if curr > prev * (1 + tolerance):
            increases += 1
    return increases >= max(1, len(values) // 2)


def _trend_status(drift_ratio: float, ratio_to_baseline: float | None) -> str:
    if ratio_to_baseline is not None and ratio_to_baseline >= 2.0:
        return "alarm"
    if drift_ratio >= ALARM_DRIFT_RATIO or (
        ratio_to_baseline is not None and ratio_to_baseline >= 1.5
    ):
        return "alert"
    if drift_ratio >= ALERT_DRIFT_RATIO:
        return "watch"
    return "stable"


def compare_recording_trends(
    primary: Path,
    knowledge: KnowledgeStore,
    baselines: BaselineStore,
    *,
    sensor_ids: list[str] | None = None,
    mat_files: list[Path] | None = None,
    metric: str = "rms",
) -> TrendComparison:
    """
    Compute per-sensor metric drift across sibling recordings.

    Loads each .mat file and extracts the requested metric (default RMS).
    """
    paths = mat_files or discover_sibling_recordings(primary)
    if not paths:
        raise FileNotFoundError(f"No recordings found for trend analysis: {primary}")

    sensors = sensor_ids or list(SENSOR_IDS)
    labels = [p.stem for p in paths]

    series: dict[str, list[float]] = {sid: [] for sid in sensors}
    for path in paths:
        bundle = load_mat_signal(path, knowledge=knowledge)
        for sid in sensors:
            if sid not in bundle.sensors:
                continue
            waveform = bundle.sensors[sid]
            if metric == "rms":
                series[sid].append(_compute_rms(waveform))
            else:
                raise ValueError(f"Unsupported trend metric: {metric}")

    comparison = TrendComparison(
        primary_recording=primary.stem,
        recording_paths=[str(p) for p in paths],
        recording_labels=labels,
    )

    if len(paths) < 2:
        comparison.notes.append(
            "Only one recording available — trend requires sibling files in the same folder."
        )
        return comparison

    for sid in sensors:
        values = series.get(sid, [])
        if not values:
            continue
        baseline = baselines.get_metric(sid, "time_domain", "rms")
        first_v = values[0]
        last_v = values[-1]
        drift = last_v / first_v if first_v > 0 else 1.0
        ratio_baseline = last_v / baseline if baseline and baseline > 0 else None
        rising = _is_monotonic_rising(values)
        status = _trend_status(drift, ratio_baseline)

        note_parts: list[str] = []
        if rising:
            note_parts.append("rising across recordings")
        if drift >= ALERT_DRIFT_RATIO:
            note_parts.append(f"drift {drift:.2f}x first→last")

        comparison.sensors[sid] = SensorTrend(
            sensor_id=sid,
            metric=metric,
            recording_labels=labels,
            values=values,
            baseline=baseline,
            first_value=first_v,
            last_value=last_v,
            drift_ratio=drift,
            ratio_to_baseline=ratio_baseline,
            monotonic_rising=rising,
            status=status,
            notes="; ".join(note_parts),
        )

    ims = comparison.sensors.get("AN6")
    if ims and (ims.monotonic_rising or ims.status in ("alert", "alarm")):
        comparison.notes.append(
            "AN6 (IMS) shows upward RMS trend — weak single-file IMS damage may be emerging."
        )

    rising_alarms = [
        sid
        for sid, t in comparison.sensors.items()
        if t.monotonic_rising and t.status in ("alert", "alarm", "watch")
    ]
    if rising_alarms:
        comparison.notes.append(
            f"Rising trend on: {', '.join(rising_alarms)}"
        )

    return comparison

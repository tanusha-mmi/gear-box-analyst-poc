"""Fast first-pass screening — compare live RMS to healthy baselines."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from src.gearbox_analyst.capabilities.signal_processing.time_domain import analyze_time_domain
from src.gearbox_analyst.domain.constants import SENSOR_IDS
from src.gearbox_analyst.domain.models import Evidence, EvidenceStatus, SignalBundle
from src.gearbox_analyst.infrastructure.loaders.baseline_store import BaselineStore
from src.gearbox_analyst.infrastructure.loaders.knowledge import KnowledgeStore


@dataclass
class SensorScreening:
    """Screening outcome for one accelerometer channel."""

    sensor_id: str
    rms: float
    baseline_rms: float | None
    alert_threshold: float | None
    alarm_threshold: float | None
    status: EvidenceStatus
    ratio_to_baseline: float | None = None


@dataclass
class ScreeningResult:
    """RMS screening across all sensors for one recording."""

    source_path: Path
    sensors: dict[str, SensorScreening] = field(default_factory=dict)

    @property
    def alarm_sensors(self) -> list[str]:
        return [
            sid
            for sid, row in self.sensors.items()
            if row.status == EvidenceStatus.ALARM
        ]

    @property
    def alert_sensors(self) -> list[str]:
        return [
            sid
            for sid, row in self.sensors.items()
            if row.status == EvidenceStatus.ALERT
        ]

    @property
    def flagged_sensors(self) -> list[str]:
        """Sensors at alert or alarm — candidates for deep-dive analysis."""
        return [
            sid
            for sid, row in self.sensors.items()
            if row.status in (EvidenceStatus.ALERT, EvidenceStatus.ALARM)
        ]

    def to_evidence(self) -> list[Evidence]:
        """Convert screening rows to auditable evidence objects."""
        items: list[Evidence] = []
        for row in self.sensors.values():
            items.append(
                Evidence(
                    sensor_id=row.sensor_id,
                    metric="rms",
                    value=row.rms,
                    baseline=row.baseline_rms,
                    threshold=row.alarm_threshold,
                    status=row.status,
                    tool_id="baseline_comparison",
                    notes=(
                        f"ratio={row.ratio_to_baseline:.2f}x baseline"
                        if row.ratio_to_baseline is not None
                        else ""
                    ),
                )
            )
        return items


def _classify_rms(
    rms: float,
    baseline_rms: float | None,
    alert_multiplier: float,
    alarm_multiplier: float,
) -> tuple[EvidenceStatus, float | None, float | None, float | None]:
    if baseline_rms is None or baseline_rms <= 0:
        return EvidenceStatus.NOT_AVAILABLE, None, None, None

    alert_threshold = baseline_rms * alert_multiplier
    alarm_threshold = baseline_rms * alarm_multiplier
    ratio = rms / baseline_rms

    if rms >= alarm_threshold:
        status = EvidenceStatus.ALARM
    elif rms >= alert_threshold:
        status = EvidenceStatus.ALERT
    else:
        status = EvidenceStatus.NORMAL

    return status, alert_threshold, alarm_threshold, ratio


def screen_recording(
    bundle: SignalBundle,
    baselines: BaselineStore,
    knowledge: KnowledgeStore | None = None,
) -> ScreeningResult:
    """
    Compare each sensor's RMS to healthy baseline × alert/alarm multipliers.

    Uses thresholds from baselines.json (default alert 1.5×, alarm 2.0×).
    """
    _ = knowledge  # reserved for future kurtosis / catalog-driven screening
    thresholds = baselines.get_thresholds()
    alert_mult = thresholds["alert_multiplier"]
    alarm_mult = thresholds["alarm_multiplier"]

    if not baselines.is_populated():
        raise ValueError(
            "Baselines are not populated — run `py -m src.gearbox_analyst build-baselines` first."
        )

    result = ScreeningResult(source_path=bundle.source_path)

    for sensor_id in SENSOR_IDS:
        waveform = bundle.sensors[sensor_id]
        rms = analyze_time_domain(sensor_id, waveform).metrics["rms"]
        baseline_rms = baselines.get_metric(sensor_id, "time_domain", "rms")

        status, alert_thr, alarm_thr, ratio = _classify_rms(
            rms, baseline_rms, alert_mult, alarm_mult
        )

        result.sensors[sensor_id] = SensorScreening(
            sensor_id=sensor_id,
            rms=rms,
            baseline_rms=baseline_rms,
            alert_threshold=alert_thr,
            alarm_threshold=alarm_thr,
            status=status,
            ratio_to_baseline=ratio,
        )

    return result

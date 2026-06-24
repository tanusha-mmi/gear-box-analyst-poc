"""Evidence engine — turn screening and analysis outputs into auditable facts."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from src.gearbox_analyst.capabilities.signal_processing.baseline_builder import analyze_recording
from src.gearbox_analyst.domain.models import AnalysisResult, Evidence, EvidenceStatus, SignalBundle
from src.gearbox_analyst.infrastructure.loaders.baseline_store import BaselineStore
from src.gearbox_analyst.infrastructure.loaders.knowledge import KnowledgeStore
from src.gearbox_analyst.capabilities.screening.screening import ScreeningResult

ALERT_MULTIPLIER = 1.5
ALARM_MULTIPLIER = 2.0
BEARING_PEAK_MULTIPLIER = 5.0
BEARING_PEAK_MIN_ABSOLUTE = 0.01


@dataclass
class EvidenceItem:
    """Numbered evidence entry for traceability in reports."""

    evidence_id: str
    evidence: Evidence


@dataclass
class EvidenceBundle:
    """All evidence collected for one recording."""

    items: list[EvidenceItem] = field(default_factory=list)

    def by_id(self) -> dict[str, EvidenceItem]:
        return {item.evidence_id: item for item in self.items}

    def find(
        self,
        sensor_id: str | None = None,
        metric: str | None = None,
        tool_id: str | None = None,
    ) -> list[EvidenceItem]:
        matches: list[EvidenceItem] = []
        for item in self.items:
            ev = item.evidence
            if sensor_id and ev.sensor_id != sensor_id:
                continue
            if metric and ev.metric != metric:
                continue
            if tool_id and ev.tool_id != tool_id:
                continue
            matches.append(item)
        return matches

    def metric_value(self, sensor_id: str, metric: str) -> float | None:
        for item in self.find(sensor_id=sensor_id, metric=metric):
            if item.evidence.value is not None:
                return item.evidence.value
        return None

    def has_elevated(self, sensor_id: str, metric: str) -> bool:
        for item in self.find(sensor_id=sensor_id, metric=metric):
            if item.evidence.status in (EvidenceStatus.ALERT, EvidenceStatus.ALARM):
                return True
        return False


def _next_id(counter: int) -> tuple[str, int]:
    return f"E{counter:03d}", counter + 1


def _classify_vs_baseline(
    value: float,
    baseline: float | None,
    alert_mult: float = ALERT_MULTIPLIER,
    alarm_mult: float = ALARM_MULTIPLIER,
) -> tuple[EvidenceStatus, float | None, float | None]:
    if baseline is None or baseline <= 0:
        return EvidenceStatus.NOT_AVAILABLE, None, None
    alert_thr = baseline * alert_mult
    alarm_thr = baseline * alarm_mult
    if value >= alarm_thr:
        return EvidenceStatus.ALARM, alert_thr, alarm_thr
    if value >= alert_thr:
        return EvidenceStatus.ALERT, alert_thr, alarm_thr
    return EvidenceStatus.NORMAL, alert_thr, alarm_thr


def _classify_vs_threshold(
    value: float,
    threshold: float,
    alert_ratio: float = 1.0,
    alarm_ratio: float = 1.0,
) -> tuple[EvidenceStatus, float, float]:
    alert_thr = threshold * alert_ratio
    alarm_thr = threshold * alarm_ratio
    if value >= alarm_thr:
        return EvidenceStatus.ALARM, alert_thr, alarm_thr
    if value >= alert_thr:
        return EvidenceStatus.ALERT, alert_thr, alarm_thr
    return EvidenceStatus.NORMAL, alert_thr, alarm_thr


def _append_metric_evidence(
    items: list[EvidenceItem],
    counter: int,
    sensor_id: str,
    metric: str,
    value: float,
    baseline: float | None,
    tool_id: str,
    threshold: float | None = None,
    use_absolute_threshold: bool = False,
    notes: str = "",
    knowledge: KnowledgeStore | None = None,
) -> int:
    if use_absolute_threshold and threshold is not None:
        status, alert_thr, alarm_thr = _classify_vs_threshold(value, threshold)
    else:
        status, alert_thr, alarm_thr = _classify_vs_baseline(value, baseline)

    evidence_id, counter = _next_id(counter)

    # Look up source information for this metric
    source_id = ""
    line_start = None
    line_end = None
    if knowledge:
        source_info = knowledge.get_source_for_metric(metric, tool_id)
        if source_info:
            source_id = source_info.get("source_id", "")
            line_start = source_info.get("line_start")
            line_end = source_info.get("line_end")

    items.append(
        EvidenceItem(
            evidence_id=evidence_id,
            evidence=Evidence(
                sensor_id=sensor_id,
                metric=metric,
                value=value,
                baseline=baseline if not use_absolute_threshold else threshold,
                threshold=alarm_thr or threshold,
                status=status,
                tool_id=tool_id,
                notes=notes,
                source_id=source_id,
                line_start=line_start,
                line_end=line_end,
            ),
        )
    )
    return counter


def _bearing_metric_keys(bearing_id: str) -> tuple[str, str]:
    return f"{bearing_id}_BPFI", f"{bearing_id}_BPFO"


def _collect_from_sensor_metrics(
    items: list[EvidenceItem],
    counter: int,
    sensor_id: str,
    metrics: dict[str, Any],
    baselines: BaselineStore,
    knowledge: KnowledgeStore,
) -> int:
    td = metrics.get("time_domain", {})
    if "rms" in td and not any(
        i.evidence.sensor_id == sensor_id and i.evidence.metric == "rms"
        for i in items
    ):
        counter = _append_metric_evidence(
            items,
            counter,
            sensor_id,
            "rms",
            float(td["rms"]),
            baselines.get_metric(sensor_id, "time_domain", "rms"),
            "time_domain",
            knowledge=knowledge,
        )

    spectral = metrics.get("spectral_bands", {})
    for metric, value in spectral.items():
        counter = _append_metric_evidence(
            items,
            counter,
            sensor_id,
            metric,
            float(value),
            baselines.get_metric(sensor_id, "spectral_bands", metric),
            _tool_for_spectral_metric(metric),
            knowledge=knowledge,
        )

    shaft = metrics.get("shaft_orders", {})
    for metric, value in shaft.items():
        counter = _append_metric_evidence(
            items,
            counter,
            sensor_id,
            metric,
            float(value),
            baselines.get_metric(sensor_id, "shaft_orders", metric),
            "shaft_frequency",
            knowledge=knowledge,
        )

    bearing = metrics.get("bearing_envelope", {})
    for metric, value in bearing.items():
        baseline = baselines.get_metric(sensor_id, "bearing_envelope", metric)
        status = _bearing_peak_status(float(value), baseline)
        evidence_id, counter = _next_id(counter)

        # Look up source information for bearing metrics
        source_id = ""
        line_start = None
        line_end = None
        source_info = knowledge.get_source_for_metric(metric, "bearing_frequencies")
        if source_info:
            source_id = source_info.get("source_id", "")
            line_start = source_info.get("line_start")
            line_end = source_info.get("line_end")

        items.append(
            EvidenceItem(
                evidence_id=evidence_id,
                evidence=Evidence(
                    sensor_id=sensor_id,
                    metric=metric,
                    value=float(value),
                    baseline=baseline,
                    threshold=(
                        max((baseline or 0) * BEARING_PEAK_MULTIPLIER, BEARING_PEAK_MIN_ABSOLUTE)
                        if baseline
                        else BEARING_PEAK_MIN_ABSOLUTE
                    ),
                    status=status,
                    tool_id="bearing_frequencies",
                    notes="envelope peak at bearing defect frequency",
                    source_id=source_id,
                    line_start=line_start,
                    line_end=line_end,
                ),
            )
        )

    return counter


def _tool_for_spectral_metric(metric: str) -> str:
    if metric == "ser_at_hss_gmf":
        return "sideband_analysis"
    if "envelope" in metric:
        return "envelope_analysis"
    if "gmf" in metric:
        return "band_energy"
    return "fft"


def _bearing_peak_status(value: float, baseline: float | None) -> EvidenceStatus:
    if baseline and baseline > 0:
        if value >= baseline * BEARING_PEAK_MULTIPLIER:
            return EvidenceStatus.ALARM
        if value >= baseline * ALERT_MULTIPLIER:
            return EvidenceStatus.ALERT
    if value >= BEARING_PEAK_MIN_ABSOLUTE:
        return EvidenceStatus.ALARM
    return EvidenceStatus.NORMAL


def _collect_from_analysis_results(
    items: list[EvidenceItem],
    counter: int,
    results: list[AnalysisResult],
    baselines: BaselineStore,
    knowledge: KnowledgeStore,
) -> int:
    existing = {(i.evidence.sensor_id, i.evidence.metric) for i in items}

    for result in results:
        for metric, value in result.metrics.items():
            if (result.sensor_id, metric) in existing:
                continue

            baseline = _baseline_for_analysis_metric(
                baselines, result.sensor_id, metric, result.tool_id
            )
            threshold = None
            use_absolute = False
            if metric == "ser_at_hss_gmf":
                ser_cfg = knowledge.get_tool_config("sideband_analysis")
                threshold = float(ser_cfg["thresholds"]["healthy_ser_max"])
                use_absolute = True

            counter = _append_metric_evidence(
                items,
                counter,
                result.sensor_id,
                metric,
                float(value),
                baseline,
                result.tool_id,
                threshold=threshold,
                use_absolute_threshold=use_absolute,
                knowledge=knowledge,
            )
            existing.add((result.sensor_id, metric))

    return counter


def _baseline_for_analysis_metric(
    baselines: BaselineStore,
    sensor_id: str,
    metric: str,
    tool_id: str,
) -> float | None:
    for section in ("spectral_bands", "shaft_orders", "bearing_envelope", "time_domain"):
        value = baselines.get_metric(sensor_id, section, metric)
        if value is not None:
            return value
    return None


def collect_evidence(
    screening: ScreeningResult,
    analysis_results: list[AnalysisResult],
    baselines: BaselineStore,
    knowledge: KnowledgeStore,
    bundle: SignalBundle | None = None,
) -> EvidenceBundle:
    """
    Build numbered evidence from screening, deep-dive results, and full sensor metrics.

    When a bundle is supplied, supplementary metrics are collected so physics rules
    (e.g. AN7 SER on damaged recordings) are available even if RMS screening was normal.
    """
    items: list[EvidenceItem] = []
    counter = 1

    for ev in screening.to_evidence():
        evidence_id, counter = _next_id(counter)
        items.append(EvidenceItem(evidence_id=evidence_id, evidence=ev))

    counter = _collect_from_analysis_results(
        items, counter, analysis_results, baselines, knowledge
    )

    if bundle is not None:
        full_metrics = analyze_recording(bundle, knowledge=knowledge)
        for sensor_id, sensor_metrics in full_metrics.items():
            counter = _collect_from_sensor_metrics(
                items, counter, sensor_id, sensor_metrics, baselines, knowledge
            )

    return EvidenceBundle(items=_dedupe_evidence(items))


def _dedupe_evidence(items: list[EvidenceItem]) -> list[EvidenceItem]:
    """Keep the strongest status when the same sensor+metric appears twice."""
    priority = {
        EvidenceStatus.NOT_AVAILABLE: 0,
        EvidenceStatus.NORMAL: 1,
        EvidenceStatus.ALERT: 2,
        EvidenceStatus.ALARM: 3,
    }
    best: dict[tuple[str, str], EvidenceItem] = {}
    for item in items:
        key = (item.evidence.sensor_id, item.evidence.metric)
        current = best.get(key)
        if current is None or priority[item.evidence.status] > priority[current.evidence.status]:
            best[key] = item

    deduped = list(best.values())
    for index, item in enumerate(deduped, start=1):
        item.evidence_id = f"E{index:03d}"
    return deduped

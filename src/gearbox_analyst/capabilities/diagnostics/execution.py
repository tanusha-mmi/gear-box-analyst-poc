"""Analysis planner — select deep-dive tools for flagged sensors."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

import numpy as np

from src.gearbox_analyst.capabilities.signal_processing.frequency import analyze_band, compute_psd
from src.gearbox_analyst.capabilities.signal_processing.physics import (
    analyze_bearing_peaks,
    analyze_envelope_band_energy,
    analyze_hss_ser,
    get_envelope_band_for_sensor,
)
from src.gearbox_analyst.capabilities.signal_processing.time_domain import analyze_time_domain
from src.gearbox_analyst.domain.models import AnalysisResult, SignalBundle
from src.gearbox_analyst.infrastructure.loaders.knowledge import KnowledgeStore
from src.gearbox_analyst.capabilities.screening.screening import ScreeningResult, SensorScreening

BEARING_MONITORING_GROUP = "bearing_monitoring"

BEARING_DEFECT_MAP: dict[str, list[tuple[str, tuple[str, ...]]]] = {
    "AN5": [("LS-SH-A", ("BPFI",)), ("LS-SH-B", ("BPFO",))],
    "AN6": [("IMS-SH-A", ("BPFI",)), ("IMS-SH-B", ("BPFO",))],
    "AN8": [("HS-SH-A", ("BPFI", "BPFO"))],
    "AN9": [("HS-SH-B", ("BPFI", "BPFO"))],
    "AN10": [("PLC-A", ("BPFI",))],
}

GMF_BAND_BY_SENSOR: dict[str, tuple[str, str]] = {
    "AN3": ("planetary_gmf", "planetary_gmf_36_45_hz"),
    "AN4": ("planetary_gmf", "planetary_gmf_36_45_hz"),
    "AN10": ("planetary_gmf", "planetary_gmf_36_45_hz"),
    "AN6": ("ims_gmf", "ims_gmf"),
    "AN7": ("hss_gmf", "hss_gmf"),
}


@dataclass(frozen=True)
class PlannedAnalysis:
    """One analysis tool scheduled for a sensor."""

    sensor_id: str
    tool_id: str
    trigger: str


@dataclass
class AnalysisPlan:
    """Deep-dive tool schedule derived from screening results."""

    screening: ScreeningResult
    planned: list[PlannedAnalysis] = field(default_factory=list)

    def tools_for_sensor(self, sensor_id: str) -> list[str]:
        return [item.tool_id for item in self.planned if item.sensor_id == sensor_id]

    def unique_pairs(self) -> list[PlannedAnalysis]:
        seen: set[tuple[str, str]] = set()
        unique: list[PlannedAnalysis] = []
        for item in self.planned:
            key = (item.sensor_id, item.tool_id)
            if key in seen:
                continue
            seen.add(key)
            unique.append(item)
        return unique


def _sensor_registry_entry(knowledge: KnowledgeStore, sensor_id: str) -> dict[str, Any]:
    return knowledge.raw("component_registry.json")["sensor_registry"][sensor_id]


def is_bearing_sensor(sensor_id: str, knowledge: KnowledgeStore) -> bool:
    entry = _sensor_registry_entry(knowledge, sensor_id)
    groups = entry.get("monitoring_groups", [])
    return (
        BEARING_MONITORING_GROUP in groups
        or bool(entry.get("bearing_id"))
        or bool(entry.get("bearing_ids"))
        or sensor_id in BEARING_DEFECT_MAP
    )


def is_gear_mesh_sensor(sensor_id: str, knowledge: KnowledgeStore) -> bool:
    """Sensors with a defined GMF band target (excludes bearing-only channels)."""
    _ = knowledge
    return sensor_id in GMF_BAND_BY_SENSOR


def build_analysis_plan(
    screening: ScreeningResult,
    knowledge: KnowledgeStore,
) -> AnalysisPlan:
    """
    Map screening flags to analysis tools using analysis_tool_catalog deep_dive_triggers.

    - ALARM sensors → FFT + gear mesh frequency checks
    - Bearing monitors at alert/alarm → envelope + bearing defect frequencies
    - Gear mesh sensors at alarm → sideband analysis + band energy
    """
    catalog = knowledge.raw("analysis_tool_catalog.json")
    triggers = catalog["deep_dive_triggers"]
    planned: list[PlannedAnalysis] = []

    for sensor_id, row in screening.sensors.items():
        _append_triggers(planned, sensor_id, row, triggers, knowledge)

    return AnalysisPlan(screening=screening, planned=_dedupe_planned(planned))


def _append_triggers(
    planned: list[PlannedAnalysis],
    sensor_id: str,
    row: SensorScreening,
    triggers: dict[str, list[str]],
    knowledge: KnowledgeStore,
) -> None:
    from src.gearbox_analyst.domain.models import EvidenceStatus

    if row.status == EvidenceStatus.ALARM:
        for tool_id in triggers.get("rms_above_baseline_alarm", []):
            planned.append(
                PlannedAnalysis(sensor_id, tool_id, "rms_above_baseline_alarm")
            )

    if row.status in (EvidenceStatus.ALERT, EvidenceStatus.ALARM) and is_bearing_sensor(
        sensor_id, knowledge
    ):
        for tool_id in triggers.get("bearing_sensor_elevated", []):
            planned.append(
                PlannedAnalysis(sensor_id, tool_id, "bearing_sensor_elevated")
            )

    if row.status == EvidenceStatus.ALARM and is_gear_mesh_sensor(sensor_id, knowledge):
        for tool_id in triggers.get("gmf_sidebands_detected", []):
            planned.append(
                PlannedAnalysis(sensor_id, tool_id, "gmf_sidebands_detected")
            )

    # AN7 at alarm always needs SER — primary scuffing indicator on D1
    if sensor_id == "AN7" and row.status == EvidenceStatus.ALARM:
        planned.append(
            PlannedAnalysis(sensor_id, "sideband_analysis", "hss_scuffing_screen")
        )


def _dedupe_planned(planned: list[PlannedAnalysis]) -> list[PlannedAnalysis]:
    seen: set[tuple[str, str, str]] = set()
    unique: list[PlannedAnalysis] = []
    for item in planned:
        key = (item.sensor_id, item.tool_id, item.trigger)
        if key in seen:
            continue
        seen.add(key)
        unique.append(item)
    return unique


def run_analysis_tool(
    tool_id: str,
    sensor_id: str,
    bundle: SignalBundle,
    knowledge: KnowledgeStore,
) -> AnalysisResult:
    """Execute one planned analysis tool on a sensor waveform."""
    waveform = bundle.sensors[sensor_id]
    fs = bundle.sample_rate_hz
    hss_rpm = bundle.hss_rpm
    band_defs = knowledge.get_tool_config("band_energy")["band_definitions"]

    if tool_id in ("rms", "kurtosis"):
        return analyze_time_domain(sensor_id, waveform)

    if tool_id == "fft":
        freqs, amps = compute_psd(waveform, fs)
        mask = freqs <= 20_000
        return AnalysisResult(
            tool_id="fft",
            sensor_id=sensor_id,
            metrics={
                "spectral_peak_hz": float(freqs[mask][np.argmax(amps[mask])]),
                "spectral_peak_amplitude": float(np.max(amps[mask])),
                "total_amplitude_0_20khz": float(np.sum(amps[mask])),
            },
        )

    if tool_id == "gear_mesh_frequency":
        return _run_gear_mesh_frequency(
            sensor_id, waveform, fs, knowledge, band_defs, hss_rpm
        )

    if tool_id == "band_energy":
        return _run_band_energy(sensor_id, waveform, fs, band_defs)

    if tool_id == "sideband_analysis":
        if sensor_id == "AN7":
            return analyze_hss_ser(sensor_id, waveform, fs, knowledge, hss_rpm)
        band_key, band_name = GMF_BAND_BY_SENSOR.get(sensor_id, ("hss_gmf", "hss_gmf"))
        band = band_defs[band_key]
        return analyze_band(
            sensor_id,
            waveform,
            fs,
            band["center_hz_at_1800"],
            band["bandwidth_hz"],
            band_name,
        )

    if tool_id == "envelope_analysis":
        return _run_envelope_analysis(sensor_id, waveform, fs, knowledge)

    if tool_id == "bearing_frequencies":
        return _run_bearing_frequencies(sensor_id, waveform, fs, knowledge, hss_rpm)

    if tool_id == "shaft_frequency":
        shaft_ref = knowledge.raw("frequency_reference.json")["shaft_frequencies"]
        op_key = "hz_at_1800" if abs(hss_rpm - 1800) < abs(hss_rpm - 1200) else "hz_at_1200"
        carrier_hz = float(shaft_ref["rotor_carrier"][op_key])
        return analyze_band(sensor_id, waveform, fs, carrier_hz, 0.1, "shaft_1x")

    raise KeyError(f"No runner for analysis tool: {tool_id}")


def _run_gear_mesh_frequency(
    sensor_id: str,
    waveform: np.ndarray,
    fs: float,
    knowledge: KnowledgeStore,
    band_defs: dict[str, Any],
    hss_rpm: float,
) -> AnalysisResult:
    if sensor_id in GMF_BAND_BY_SENSOR:
        band_key, band_name = GMF_BAND_BY_SENSOR[sensor_id]
        band = band_defs[band_key]
        return analyze_band(
            sensor_id,
            waveform,
            fs,
            band["center_hz_at_1800"],
            band["bandwidth_hz"],
            band_name,
        )

    gmfs = knowledge.get_gmf_for_sensor(sensor_id, hss_rpm)
    if gmfs:
        stage, gmf_hz = gmfs[0]
        _ = stage
        return analyze_band(sensor_id, waveform, fs, gmf_hz, gmf_hz * 0.03, "gmf")

    return AnalysisResult(
        tool_id="gear_mesh_frequency",
        sensor_id=sensor_id,
        metrics={},
        metadata={"note": "no GMF mapping for sensor"},
    )


def _run_band_energy(
    sensor_id: str,
    waveform: np.ndarray,
    fs: float,
    band_defs: dict[str, Any],
) -> AnalysisResult:
    if sensor_id not in GMF_BAND_BY_SENSOR:
        return AnalysisResult(
            tool_id="band_energy",
            sensor_id=sensor_id,
            metrics={},
            metadata={"note": "no default band for sensor"},
        )
    band_key, band_name = GMF_BAND_BY_SENSOR[sensor_id]
    band = band_defs[band_key]
    return analyze_band(
        sensor_id,
        waveform,
        fs,
        band["center_hz_at_1800"],
        band["bandwidth_hz"],
        band_name,
    )


def _run_envelope_analysis(
    sensor_id: str,
    waveform: np.ndarray,
    fs: float,
    knowledge: KnowledgeStore,
) -> AnalysisResult:
    envelope_band = get_envelope_band_for_sensor(sensor_id, knowledge)
    if not envelope_band:
        return AnalysisResult(
            tool_id="envelope_analysis",
            sensor_id=sensor_id,
            metrics={},
            metadata={"note": "no envelope band configured"},
        )
    low, high = envelope_band
    metric_name = "envelope_band_energy"
    if sensor_id in ("AN3", "AN4"):
        metric_name = "envelope_8_18_khz_energy"
    return analyze_envelope_band_energy(sensor_id, waveform, fs, low, high, metric_name)


def _run_bearing_frequencies(
    sensor_id: str,
    waveform: np.ndarray,
    fs: float,
    knowledge: KnowledgeStore,
    hss_rpm: float,
) -> AnalysisResult:
    envelope_band = get_envelope_band_for_sensor(sensor_id, knowledge)
    if not envelope_band:
        return AnalysisResult(
            tool_id="bearing_frequencies",
            sensor_id=sensor_id,
            metrics={},
            metadata={"note": "no envelope band for bearing demodulation"},
        )

    low, high = envelope_band
    bearing_specs = BEARING_DEFECT_MAP.get(sensor_id)
    if not bearing_specs:
        bearing_ids = knowledge.get_bearings_for_sensor(sensor_id)
        bearing_specs = [(bid, ("BPFI", "BPFO")) for bid in bearing_ids]

    if not bearing_specs:
        return AnalysisResult(
            tool_id="bearing_frequencies",
            sensor_id=sensor_id,
            metrics={},
            metadata={"note": "no bearings mapped to sensor"},
        )

    combined: dict[str, float] = {}
    metadata: dict[str, Any] = {"bearings_checked": []}
    for bearing_id, defects in bearing_specs:
        res = analyze_bearing_peaks(
            sensor_id, waveform, fs, knowledge,
            bearing_id, low, high, hss_rpm, defects,
        )
        combined.update(res.metrics)
        metadata["bearings_checked"].append(bearing_id)

    return AnalysisResult(
        tool_id="bearing_frequencies",
        sensor_id=sensor_id,
        metrics=combined,
        metadata=metadata,
    )


def execute_analysis_plan(
    bundle: SignalBundle,
    plan: AnalysisPlan,
    knowledge: KnowledgeStore,
) -> list[AnalysisResult]:
    """Run all unique planned tools and return analysis results."""
    results: list[AnalysisResult] = []
    for item in plan.unique_pairs():
        result = run_analysis_tool(item.tool_id, item.sensor_id, bundle, knowledge)
        result.tool_id = item.tool_id
        results.append(result)
    return results

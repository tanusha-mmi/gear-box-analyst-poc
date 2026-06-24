"""Physics-based checks: GMF sidebands (SER), envelope demodulation, bearing peaks."""

from __future__ import annotations

import numpy as np
from scipy.signal import butter, filtfilt, hilbert, welch

from src.gearbox_analyst.capabilities.signal_processing.frequency import band_energy, compute_psd, peak_amplitude_near
from src.gearbox_analyst.domain.models import AnalysisResult
from src.gearbox_analyst.infrastructure.loaders.knowledge import KnowledgeStore

BEARING_DEFECT_KEYS = {
    "BPFO": "outer_race_bpfo",
    "BPFI": "inner_race_bpfi",
    "BSF": "ball_spin_bsf",
    "FTF": "cage_ftf",
}


def bandpass_filter(
    waveform: np.ndarray,
    sample_rate_hz: float,
    low_hz: float,
    high_hz: float,
    order: int = 4,
) -> np.ndarray:
    nyquist = sample_rate_hz / 2.0
    low = max(low_hz / nyquist, 1e-4)
    high = min(high_hz / nyquist, 0.999)
    if low >= high:
        return np.asarray(waveform, dtype=float).ravel()
    b, a = butter(order, [low, high], btype="band")
    return filtfilt(b, a, np.asarray(waveform, dtype=float).ravel())


def compute_envelope_spectrum(
    waveform: np.ndarray,
    sample_rate_hz: float,
    band_low_hz: float,
    band_high_hz: float,
) -> tuple[np.ndarray, np.ndarray]:
    """Bandpass → Hilbert envelope → Welch spectrum of envelope signal."""
    filtered = bandpass_filter(waveform, sample_rate_hz, band_low_hz, band_high_hz)
    envelope = np.abs(hilbert(filtered))
    return compute_psd(envelope, sample_rate_hz)


def compute_ser(
    freqs: np.ndarray,
    amplitudes: np.ndarray,
    gmf_hz: float,
    modulator_hz: float,
    sideband_count: int = 6,
) -> float:
    """
    Sideband Energy Ratio at a gear mesh frequency.

    SER = sum(sideband amplitudes each side) / center GMF amplitude.
  Healthy gears typically SER < 1; severe damage > 3 (NREL round robin).
    """
    center = peak_amplitude_near(freqs, amplitudes, gmf_hz, tolerance_percent=1.0)
    if center <= 0:
        return 0.0

    sideband_sum = 0.0
    for n in range(1, sideband_count + 1):
        lower = gmf_hz - n * modulator_hz
        upper = gmf_hz + n * modulator_hz
        sideband_sum += peak_amplitude_near(freqs, amplitudes, lower, tolerance_percent=1.5)
        sideband_sum += peak_amplitude_near(freqs, amplitudes, upper, tolerance_percent=1.5)

    return float(sideband_sum / center)


def analyze_hss_ser(
    sensor_id: str,
    waveform: np.ndarray,
    sample_rate_hz: float,
    knowledge: KnowledgeStore,
    hss_rpm: float,
) -> AnalysisResult:
    gmf_hz = knowledge.get_gmf_hz("high_speed_stage", hss_rpm)
    shaft = knowledge.raw("frequency_reference.json")["shaft_frequencies"]["generator_shaft"]
    op_key = "hz_at_1800" if abs(hss_rpm - 1800) < abs(hss_rpm - 1200) else "hz_at_1200"
    modulator_hz = float(shaft[op_key])

    freqs, amps = compute_psd(waveform, sample_rate_hz)
    ser = compute_ser(freqs, amps, gmf_hz, modulator_hz)

    return AnalysisResult(
        tool_id="sideband_analysis",
        sensor_id=sensor_id,
        metrics={"ser_at_hss_gmf": ser},
        metadata={"gmf_hz": gmf_hz, "modulator_hz": modulator_hz},
    )


def analyze_envelope_band_energy(
    sensor_id: str,
    waveform: np.ndarray,
    sample_rate_hz: float,
    band_low_hz: float,
    band_high_hz: float,
    metric_name: str,
) -> AnalysisResult:
    freqs, amps = compute_envelope_spectrum(
        waveform, sample_rate_hz, band_low_hz, band_high_hz
    )
    total = float(np.sum(amps))
    return AnalysisResult(
        tool_id="envelope_analysis",
        sensor_id=sensor_id,
        metrics={metric_name: total},
        metadata={"band_low_hz": band_low_hz, "band_high_hz": band_high_hz},
    )


def analyze_bearing_peaks(
    sensor_id: str,
    waveform: np.ndarray,
    sample_rate_hz: float,
    knowledge: KnowledgeStore,
    bearing_id: str,
    band_low_hz: float,
    band_high_hz: float,
    hss_rpm: float,
    defect_types: tuple[str, ...] = ("BPFI", "BPFO"),
) -> AnalysisResult:
    """Envelope spectrum peaks at catalog bearing defect frequencies."""
    freqs, amps = compute_envelope_spectrum(
        waveform, sample_rate_hz, band_low_hz, band_high_hz
    )
    bearing_freqs = knowledge.get_bearing_frequencies(bearing_id, hss_rpm)

    metrics: dict[str, float] = {}
    for defect in defect_types:
        key = BEARING_DEFECT_KEYS.get(defect, defect.lower())
        target_hz = bearing_freqs.get(key)
        if target_hz is None:
            continue
        metrics[f"{bearing_id}_{defect}"] = peak_amplitude_near(freqs, amps, target_hz)

    return AnalysisResult(
        tool_id="bearing_frequencies",
        sensor_id=sensor_id,
        metrics=metrics,
        metadata={"bearing_id": bearing_id},
    )


def get_envelope_band_for_sensor(
    sensor_id: str,
    knowledge: KnowledgeStore,
) -> tuple[float, float] | None:
    """Return (low_hz, high_hz) envelope band for a sensor, if configured."""
    envelope_bands = knowledge.raw("frequency_reference.json").get("envelope_bands_hz")
    if not isinstance(envelope_bands, dict) or not envelope_bands:
        return None
    tool = knowledge.get_tool_config("envelope_analysis")
    band_name = tool.get("sensor_bands", {}).get(sensor_id)
    if not band_name:
        for name, bands in envelope_bands.items():
            if sensor_id in bands.get("sensors", []):
                band_name = name
                break
    if not band_name or band_name not in envelope_bands:
        return None
    bands = envelope_bands[band_name]
    return float(bands["band_low"]), float(bands["band_high"])

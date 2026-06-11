"""Frequency-domain analysis (PSD, band energy, peak detection)."""

from __future__ import annotations

import numpy as np
from scipy.signal import welch

from src.gearbox_analyst.domain.models import AnalysisResult


def compute_psd(
    waveform: np.ndarray,
    sample_rate_hz: float,
    nperseg: int = 8192,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Welch PSD estimate — returns (frequency_hz, amplitude_linear).

    Amplitude is sqrt(PSD) so band sums approximate spectral magnitude.
    """
    x = np.asarray(waveform, dtype=float).ravel()
    freqs, psd = welch(
        x,
        fs=sample_rate_hz,
        window="hann",
        nperseg=min(nperseg, len(x)),
        noverlap=min(nperseg, len(x)) // 2,
    )
    return freqs, np.sqrt(psd)


def band_energy(
    freqs: np.ndarray,
    amplitudes: np.ndarray,
    center_hz: float,
    bandwidth_hz: float,
) -> float:
    """Sum spectral amplitude within +/- bandwidth/2 of center frequency."""
    mask = (freqs >= center_hz - bandwidth_hz / 2) & (
        freqs <= center_hz + bandwidth_hz / 2
    )
    if not np.any(mask):
        return 0.0
    return float(np.sum(amplitudes[mask]))


def peak_amplitude_near(
    freqs: np.ndarray,
    amplitudes: np.ndarray,
    target_hz: float,
    tolerance_percent: float = 2.0,
) -> float:
    """Maximum amplitude within tolerance window of target_hz."""
    if target_hz <= 0:
        return 0.0
    delta = target_hz * tolerance_percent / 100.0
    mask = (freqs >= target_hz - delta) & (freqs <= target_hz + delta)
    if not np.any(mask):
        return 0.0
    return float(np.max(amplitudes[mask]))


def analyze_band(
    sensor_id: str,
    waveform: np.ndarray,
    sample_rate_hz: float,
    center_hz: float,
    bandwidth_hz: float,
    band_name: str,
) -> AnalysisResult:
    freqs, amps = compute_psd(waveform, sample_rate_hz)
    energy = band_energy(freqs, amps, center_hz, bandwidth_hz)
    peak = peak_amplitude_near(freqs, amps, center_hz)
    return AnalysisResult(
        tool_id="band_energy",
        sensor_id=sensor_id,
        metrics={f"{band_name}_energy": energy, f"{band_name}_peak": peak},
        metadata={"center_hz": center_hz, "bandwidth_hz": bandwidth_hz},
    )

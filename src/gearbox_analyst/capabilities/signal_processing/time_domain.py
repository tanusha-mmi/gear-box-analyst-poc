"""Time-domain vibration metrics (RMS, kurtosis, crest factor)."""

from __future__ import annotations

import numpy as np
from scipy.stats import kurtosis as scipy_kurtosis

from src.gearbox_analyst.domain.models import AnalysisResult


def compute_rms(waveform: np.ndarray) -> float:
    """Root mean square — overall vibration energy."""
    x = np.asarray(waveform, dtype=float).ravel()
    return float(np.sqrt(np.mean(x**2)))


def compute_kurtosis(waveform: np.ndarray) -> float:
    """Excess kurtosis — sensitivity to impulsive events."""
    x = np.asarray(waveform, dtype=float).ravel()
    if len(x) < 4:
        return 0.0
    return float(scipy_kurtosis(x, fisher=True, bias=False))


def compute_crest_factor(waveform: np.ndarray) -> float:
    """Peak magnitude divided by RMS."""
    x = np.asarray(waveform, dtype=float).ravel()
    rms = compute_rms(x)
    if rms == 0:
        return 0.0
    return float(np.max(np.abs(x)) / rms)


def compute_peak_to_peak(waveform: np.ndarray) -> float:
    x = np.asarray(waveform, dtype=float).ravel()
    return float(np.max(x) - np.min(x))


def analyze_time_domain(sensor_id: str, waveform: np.ndarray) -> AnalysisResult:
    """Run all time-domain tools for one sensor waveform."""
    return AnalysisResult(
        tool_id="time_domain",
        sensor_id=sensor_id,
        metrics={
            "rms": compute_rms(waveform),
            "kurtosis": compute_kurtosis(waveform),
            "crest_factor": compute_crest_factor(waveform),
            "peak_to_peak": compute_peak_to_peak(waveform),
        },
    )

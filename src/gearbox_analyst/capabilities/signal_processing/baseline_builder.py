"""Build healthy baselines from H1–H10 recordings."""

from __future__ import annotations

import re
from copy import deepcopy
from pathlib import Path
from typing import Any

import numpy as np

from src.gearbox_analyst.capabilities.signal_processing.frequency import analyze_band
from src.gearbox_analyst.capabilities.signal_processing.physics import (
    analyze_bearing_peaks,
    analyze_envelope_band_energy,
    analyze_hss_ser,
    get_envelope_band_for_sensor,
)
from src.gearbox_analyst.capabilities.signal_processing.time_domain import analyze_time_domain
from src.gearbox_analyst.domain.constants import HEALTHY_DATA_DIR, SENSOR_IDS
from src.gearbox_analyst.domain.models import SignalBundle
from src.gearbox_analyst.infrastructure.loaders.baseline_store import BaselineStore, load_baselines
from src.gearbox_analyst.infrastructure.loaders.knowledge import KnowledgeStore, load_knowledge
from src.gearbox_analyst.infrastructure.loaders.signal import load_mat_signal

HEALTHY_FILE_PATTERN = re.compile(r"^H\d+\.mat$", re.IGNORECASE)


def _deep_median(values: list[dict[str, Any]]) -> dict[str, Any]:
    """Median-merge nested dicts of numeric leaves."""
    if not values:
        return {}
    result: dict[str, Any] = {}
    keys = values[0].keys()
    for key in keys:
        samples = [entry[key] for entry in values]
        if isinstance(samples[0], dict):
            result[key] = _deep_median(samples)
        else:
            result[key] = float(np.median(samples))
    return result


def compute_sensor_baseline_metrics(
    sensor_id: str,
    bundle: SignalBundle,
    knowledge: KnowledgeStore,
) -> dict[str, Any]:
    """Compute all baseline fields defined in baselines.json for one sensor."""
    waveform = bundle.sensors[sensor_id]
    fs = bundle.sample_rate_hz
    hss_rpm = bundle.hss_rpm

    td = analyze_time_domain(sensor_id, waveform)
    metrics: dict[str, Any] = {"time_domain": td.metrics}

    band_defs = knowledge.get_tool_config("band_energy")["band_definitions"]
    shaft_ref = knowledge.raw("frequency_reference.json")["shaft_frequencies"]
    op_key = "hz_at_1800" if abs(hss_rpm - 1800) < abs(hss_rpm - 1200) else "hz_at_1200"
    carrier_hz = float(shaft_ref["rotor_carrier"][op_key])

    if sensor_id in ("AN3", "AN4", "AN10"):
        planetary = band_defs["planetary_gmf"]
        res = analyze_band(
            sensor_id,
            waveform,
            fs,
            planetary["center_hz_at_1800"],
            planetary["bandwidth_hz"],
            "planetary_gmf_36_45_hz",
        )
        metrics["spectral_bands"] = {
            "planetary_gmf_36_45_hz": res.metrics["planetary_gmf_36_45_hz_energy"],
        }

    if sensor_id == "AN5":
        freqs_1x = carrier_hz
        res_1x = analyze_band(sensor_id, waveform, fs, freqs_1x, 0.1, "shaft_1x")
        res_2x = analyze_band(sensor_id, waveform, fs, freqs_1x * 2, 0.15, "shaft_2x")
        metrics["shaft_orders"] = {
            "1x_0_37_hz": res_1x.metrics["shaft_1x_energy"],
            "2x_0_74_hz": res_2x.metrics["shaft_2x_energy"],
        }

    if sensor_id == "AN6":
        ims = band_defs["ims_gmf"]
        hss = band_defs["hss_gmf"]
        res_ims = analyze_band(
            sensor_id, waveform, fs,
            ims["center_hz_at_1800"], ims["bandwidth_hz"], "ims_gmf",
        )
        res_hss = analyze_band(
            sensor_id, waveform, fs,
            hss["center_hz_at_1800"], hss["bandwidth_hz"], "hss_gmf",
        )
        metrics["spectral_bands"] = {
            "ims_gmf_172_5_hz": res_ims.metrics["ims_gmf_energy"],
            "hss_gmf_660_hz": res_hss.metrics["hss_gmf_energy"],
        }

    if sensor_id == "AN7":
        hss = band_defs["hss_gmf"]
        res = analyze_band(
            sensor_id, waveform, fs,
            hss["center_hz_at_1800"], hss["bandwidth_hz"], "hss_gmf",
        )
        ser = analyze_hss_ser(sensor_id, waveform, fs, knowledge, hss_rpm)
        metrics["spectral_bands"] = {
            "hss_gmf_660_hz": res.metrics["hss_gmf_energy"],
            "ser_at_hss_gmf": ser.metrics["ser_at_hss_gmf"],
        }

    envelope_band = get_envelope_band_for_sensor(sensor_id, knowledge)
    if envelope_band:
        low, high = envelope_band

        if sensor_id in ("AN3", "AN4"):
            env = analyze_envelope_band_energy(
                sensor_id, waveform, fs, low, high, "envelope_8_18_khz_energy"
            )
            metrics.setdefault("spectral_bands", {})[
                "envelope_8_18_khz_energy"
            ] = env.metrics["envelope_8_18_khz_energy"]

        bearing_map = {
            "AN5": [("LS-SH-A", ("BPFI",)), ("LS-SH-B", ("BPFO",))],
            "AN6": [("IMS-SH-A", ("BPFI",)), ("IMS-SH-B", ("BPFO",))],
            "AN8": [("HS-SH-A", ("BPFI", "BPFO"))],
            "AN9": [("HS-SH-B", ("BPFI", "BPFO"))],
            "AN10": [("PLC-A", ("BPFI",))],
        }
        if sensor_id in bearing_map:
            bearing_metrics: dict[str, float] = {}
            for bearing_id, defects in bearing_map[sensor_id]:
                res = analyze_bearing_peaks(
                    sensor_id, waveform, fs, knowledge,
                    bearing_id, low, high, hss_rpm, defects,
                )
                for defect in defects:
                    key = f"{bearing_id}_{defect}"
                    bearing_metrics[key] = res.metrics.get(key, 0.0)
            metrics["bearing_envelope"] = bearing_metrics

    return metrics


def build_baselines_from_healthy_dir(
    healthy_dir: Path | None = None,
    knowledge: KnowledgeStore | None = None,
    baseline_store: BaselineStore | None = None,
) -> BaselineStore:
    """
    Process H1.mat–H10.mat and write median statistics to baselines.json.
    """
    healthy_dir = healthy_dir or HEALTHY_DATA_DIR
    knowledge = knowledge or load_knowledge()
    store = baseline_store or load_baselines()

    mat_files = sorted(
        p for p in healthy_dir.glob("*.mat")
        if HEALTHY_FILE_PATTERN.match(p.name)
    )
    if not mat_files:
        raise FileNotFoundError(f"No healthy H*.mat files in {healthy_dir}")

    per_sensor_runs: dict[str, list[dict[str, Any]]] = {
        sid: [] for sid in SENSOR_IDS
    }

    for mat_path in mat_files:
        bundle = load_mat_signal(mat_path, knowledge=knowledge)
        for sensor_id in SENSOR_IDS:
            per_sensor_runs[sensor_id].append(
                compute_sensor_baseline_metrics(sensor_id, bundle, knowledge)
            )

    template = deepcopy(store.load())
    template["status"] = "computed_from_healthy_h1_h10"
    template["source"] = (
        f"Median metrics from {len(mat_files)} healthy recordings in {healthy_dir.name}/"
    )

    for sensor_id in SENSOR_IDS:
        template["sensors"][sensor_id] = _deep_median(per_sensor_runs[sensor_id])

    store.save(template)
    return store


def analyze_recording(
    bundle: SignalBundle,
    knowledge: KnowledgeStore | None = None,
) -> dict[str, dict[str, Any]]:
    """Run full baseline-equivalent metrics on one recording (any condition)."""
    knowledge = knowledge or load_knowledge()
    return {
        sensor_id: compute_sensor_baseline_metrics(sensor_id, bundle, knowledge)
        for sensor_id in SENSOR_IDS
    }

"""Load NREL benchmark .mat vibration recordings."""

from __future__ import annotations

from pathlib import Path

import numpy as np
from scipy.io import loadmat

from src.gearbox_analyst.domain.constants import (
    NOMINAL_HSS_RPM,
    SAMPLE_RATE_HZ,
    SENSOR_IDS,
)
from src.gearbox_analyst.domain.models import GearboxCondition, SignalBundle
from src.gearbox_analyst.infrastructure.loaders.knowledge import KnowledgeStore, load_knowledge


def detect_condition(path: Path, knowledge: KnowledgeStore | None = None) -> GearboxCondition:
    """
    Infer healthy vs damaged from file path using data_loader_metadata.json rules.
    """
    knowledge = knowledge or load_knowledge()
    rules = (
        knowledge.get_data_loader_metadata()
        .get("condition_detection", {})
        .get("by_path_substring", {})
    )
    path_str = str(path).replace("\\", "/")

    for substring, condition in rules.items():
        if substring in path_str:
            return GearboxCondition(condition)

    name = path.stem.upper()
    if name.startswith("H"):
        return GearboxCondition.HEALTHY
    if name.startswith("D"):
        return GearboxCondition.DAMAGED
    return GearboxCondition.UNKNOWN


def _resolve_hss_rpm(
    condition: GearboxCondition,
    speed: np.ndarray | None,
    knowledge: KnowledgeStore,
) -> float:
    meta = knowledge.get_data_loader_metadata()

    if condition == GearboxCondition.HEALTHY:
        healthy = meta["healthy_files"]["speed_channel"]
        if healthy.get("use_nominal_hss_rpm"):
            return float(meta["operating_condition"]["nominal_hss_rpm"])
        return NOMINAL_HSS_RPM

    if condition == GearboxCondition.DAMAGED and speed is not None:
        return float(np.mean(speed))

    return NOMINAL_HSS_RPM


def load_mat_signal(
    path: Path | str,
    knowledge: KnowledgeStore | None = None,
    sample_rate_hz: float = SAMPLE_RATE_HZ,
) -> SignalBundle:
    """
    Read one NREL .mat file into a SignalBundle.

    Each file contains one minute of 40 kHz data for sensors AN3–AN10.
    """
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"MAT file not found: {path}")

    knowledge = knowledge or load_knowledge()
    mat = loadmat(path)

    missing = [sid for sid in SENSOR_IDS if sid not in mat]
    if missing:
        raise ValueError(f"{path.name} missing sensor variables: {missing}")

    sensors = {
        sensor_id: np.asarray(mat[sensor_id], dtype=float).ravel()
        for sensor_id in SENSOR_IDS
    }

    lengths = {sid: len(wave) for sid, wave in sensors.items()}
    if len(set(lengths.values())) != 1:
        raise ValueError(f"{path.name} sensors have unequal lengths: {lengths}")

    speed = np.asarray(mat["Speed"], dtype=float).ravel() if "Speed" in mat else None
    torque = np.asarray(mat["Torque"], dtype=float).ravel() if "Torque" in mat else None
    condition = detect_condition(path, knowledge)
    hss_rpm = _resolve_hss_rpm(condition, speed, knowledge)

    return SignalBundle(
        source_path=path.resolve(),
        condition=condition,
        sample_rate_hz=sample_rate_hz,
        hss_rpm=hss_rpm,
        sensors=sensors,
        torque=torque,
        speed_channel=speed,
    )

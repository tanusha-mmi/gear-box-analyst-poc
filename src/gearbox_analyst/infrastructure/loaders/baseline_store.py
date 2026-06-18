"""Read and write healthy baseline statistics (baselines.json)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from src.gearbox_analyst.domain.constants import BASELINES_PATH, KNOWLEDGE_DIR, SENSOR_IDS


class BaselineStore:
    """
    Healthy reference statistics per sensor.

    Populated by analysis/baseline_builder (todo #4); consumed by screening
    to decide if a damaged recording is abnormal.
    """

    def __init__(self, path: Path | None = None) -> None:
        if path is None:
            path = BASELINES_PATH if BASELINES_PATH.is_file() else KNOWLEDGE_DIR / "baselines.json"
        self.path = path
        self._data: dict[str, Any] | None = None

    def load(self, force_reload: bool = False) -> dict[str, Any]:
        if self._data is None or force_reload:
            with self.path.open(encoding="utf-8") as handle:
                self._data = json.load(handle)
        return self._data

    def save(self, data: dict[str, Any] | None = None) -> None:
        payload = data if data is not None else self._data
        if payload is None:
            raise ValueError("No baseline data to save")
        with self.path.open("w", encoding="utf-8") as handle:
            json.dump(payload, handle, indent=2)
            handle.write("\n")
        self._data = payload

    @property
    def status(self) -> str:
        return self.load().get("status", "unknown")

    def is_populated(self) -> bool:
        """True when time_domain RMS baselines exist for all sensors."""
        data = self.load()
        if data.get("status") == "template_pending_healthy_mat_processing":
            return False
        for sensor_id in SENSOR_IDS:
            sensor = data.get("sensors", {}).get(sensor_id, {})
            rms = sensor.get("time_domain", {}).get("rms")
            if rms is None:
                return False
        return True

    def get_sensor(self, sensor_id: str) -> dict[str, Any]:
        sensors = self.load().get("sensors", {})
        if sensor_id not in sensors:
            raise KeyError(f"No baseline entry for sensor: {sensor_id}")
        return sensors[sensor_id]

    def get_metric(self, sensor_id: str, *keys: str) -> float | None:
        """
        Nested lookup, e.g. get_metric("AN3", "time_domain", "rms").
        Returns None if any key is missing or value is null.
        """
        node: Any = self.get_sensor(sensor_id)
        for key in keys:
            if not isinstance(node, dict) or key not in node:
                return None
            node = node[key]
        return None if node is None else float(node)

    def get_thresholds(self) -> dict[str, float]:
        thresholds = self.load().get("alert_thresholds", {})
        return {
            "alert_multiplier": float(thresholds.get("alert_multiplier", 1.5)),
            "alarm_multiplier": float(thresholds.get("alarm_multiplier", 2.0)),
        }

    def update_sensor(self, sensor_id: str, updates: dict[str, Any]) -> None:
        """Merge updates into one sensor entry (used by baseline_builder later)."""
        data = self.load()
        sensors = data.setdefault("sensors", {})
        sensor = sensors.setdefault(sensor_id, {})
        self._deep_merge(sensor, updates)
        self._data = data

    @staticmethod
    def _deep_merge(target: dict[str, Any], updates: dict[str, Any]) -> None:
        for key, value in updates.items():
            if (
                key in target
                and isinstance(target[key], dict)
                and isinstance(value, dict)
            ):
                BaselineStore._deep_merge(target[key], value)
            else:
                target[key] = value


def load_baselines(path: Path | None = None) -> BaselineStore:
    return BaselineStore(path=path)

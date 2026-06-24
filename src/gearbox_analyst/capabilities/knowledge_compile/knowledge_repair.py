"""Post-apply repairs for known LLM compile mistakes before publish validation."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

_VERSIONS_DIR = Path(__file__).resolve().parents[4] / "knowledge" / "versions"

GMF_KINEMATICS_TO_REFERENCE: tuple[tuple[str, str, str], ...] = (
    ("planetary_stage", "planet_to_ring_gmf_hz", "planet_to_ring"),
    ("intermediate_stage", "gmf_hz", "sun_shaft_to_intermediate"),
    ("high_speed_stage", "gmf_hz", "intermediate_to_hss"),
)


def _nested_get(obj: dict[str, Any], *keys: str, default: Any = None) -> Any:
    cur: Any = obj
    for key in keys:
        if not isinstance(cur, dict):
            return default
        cur = cur.get(key)
    return cur if cur is not None else default


def _scale_hz_at_1200(hz_at_1800: float) -> float:
    return round(hz_at_1800 * 1200 / 1800, 4)


def _fallback_envelope_bands() -> dict[str, Any] | None:
    for version in ("v5", "v4", "v3", "v2"):
        path = _VERSIONS_DIR / version / "frequency_reference.json"
        if not path.is_file():
            continue
        bands = json.loads(path.read_text(encoding="utf-8")).get("envelope_bands_hz")
        if isinstance(bands, dict) and bands:
            return bands
    return None


def repair_knowledge_consistency(docs: dict[str, dict[str, Any]]) -> list[str]:
    """
    Align frequency_reference with gearbox_kinematics and fill scaled hz_at_1200 gaps.

    Returns human-readable repair notes (empty when nothing changed).
    """
    messages: list[str] = []
    kinematics = docs.get("gearbox_kinematics.json")
    frequency_reference = docs.get("frequency_reference.json")
    if not isinstance(frequency_reference, dict):
        return messages

    if isinstance(kinematics, dict):
        derived = kinematics.get("derived_kinematics") or {}
        gear_mesh = frequency_reference.setdefault("gear_mesh_frequencies", {})
        if isinstance(gear_mesh, dict):
            for stage_key, kinematics_field, mesh_key in GMF_KINEMATICS_TO_REFERENCE:
                kinematics_hz = _nested_get(derived, stage_key, kinematics_field)
                if kinematics_hz is None:
                    continue
                entry = gear_mesh.setdefault(mesh_key, {})
                if not isinstance(entry, dict):
                    continue
                reference_hz = entry.get("hz_at_1800")
                if reference_hz is None or abs(float(reference_hz) - float(kinematics_hz)) > 0.01:
                    entry["hz_at_1800"] = kinematics_hz
                    messages.append(
                        f"Synced gear_mesh_frequencies.{mesh_key}.hz_at_1800 "
                        f"to {kinematics_hz} from derived_kinematics"
                    )
                expected_1200 = _scale_hz_at_1200(float(kinematics_hz))
                reference_1200 = entry.get("hz_at_1200")
                if reference_1200 is None or abs(float(reference_1200) - expected_1200) > 0.01:
                    entry["hz_at_1200"] = expected_1200
                    messages.append(
                        f"Synced gear_mesh_frequencies.{mesh_key}.hz_at_1200 "
                        f"to {expected_1200} from kinematics"
                    )

    bearings = frequency_reference.get("bearing_defect_frequencies") or {}
    if isinstance(bearings, dict):
        for bid, entry in bearings.items():
            if not isinstance(entry, dict) or entry.get("inherits"):
                continue
            hz_1800 = entry.get("hz_at_1800")
            hz_1200 = entry.get("hz_at_1200")
            if isinstance(hz_1800, dict) and not isinstance(hz_1200, dict):
                entry["hz_at_1200"] = {
                    key: round(float(value) * 1200 / 1800, 4)
                    for key, value in hz_1800.items()
                    if isinstance(value, (int, float))
                }
                messages.append(f"Scaled bearing_defect_frequencies.{bid}.hz_at_1200 from hz_at_1800")

    envelope_bands = frequency_reference.get("envelope_bands_hz")
    if not isinstance(envelope_bands, dict) or not envelope_bands:
        fallback = _fallback_envelope_bands()
        if fallback:
            frequency_reference["envelope_bands_hz"] = fallback
            messages.append("Restored envelope_bands_hz from prior knowledge version")

    return messages

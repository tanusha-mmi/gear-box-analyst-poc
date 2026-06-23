"""Annotate NREL sensor location diagram with screening alert/alarm highlights."""

from __future__ import annotations

import base64
import json
import logging
from pathlib import Path

from src.gearbox_analyst.domain.constants import PROJECT_ROOT, SENSOR_IDS
from src.gearbox_analyst.domain.models import EvidenceStatus
from src.gearbox_analyst.capabilities.screening.screening import ScreeningResult
from src.gearbox_analyst.capabilities.reports.sensor_grey_regions import (
    TAG_DIAGRAM,
    fill_grey_pixels,
    load_sensor_pixel_map,
)

logger = logging.getLogger(__name__)

BASE_DIAGRAM = TAG_DIAGRAM
LAYOUT_PATH = BASE_DIAGRAM.parent / "sensor_annotation_layout.json"
LAYOUT_SIZE_TOLERANCE_PX = 2

ALERT_FILL = (255, 235, 59, 140)  # yellow
ALARM_FILL = (244, 67, 54, 140)  # red


def _load_layout() -> dict:
    if not LAYOUT_PATH.is_file():
        raise FileNotFoundError(f"Sensor layout not found: {LAYOUT_PATH}")
    return json.loads(LAYOUT_PATH.read_text(encoding="utf-8"))


def _status_fill(status: EvidenceStatus) -> tuple[int, int, int, int] | None:
    if status == EvidenceStatus.ALARM:
        return ALARM_FILL
    if status == EvidenceStatus.ALERT:
        return ALERT_FILL
    return None


def format_sensor_label(sensor_id: str, status: EvidenceStatus) -> str:
    """HTML sensor id for markdown tables — yellow alert, red alarm, plain black if healthy."""
    if status == EvidenceStatus.ALARM:
        return (
            f'<span style="background-color:#F44336;color:#FFFFFF;'
            f'padding:2px 6px;border-radius:3px;font-weight:600">{sensor_id}</span>'
        )
    if status == EvidenceStatus.ALERT:
        return (
            f'<span style="background-color:#FFEB3B;color:#000000;'
            f'padding:2px 6px;border-radius:3px;font-weight:600">{sensor_id}</span>'
        )
    return sensor_id


def format_status_label(status: EvidenceStatus) -> str:
    label = status.value
    if status == EvidenceStatus.ALARM:
        return (
            f'<span style="background-color:#F44336;color:#FFFFFF;'
            f'padding:2px 6px;border-radius:3px;font-weight:600">{label}</span>'
        )
    if status == EvidenceStatus.ALERT:
        return (
            f'<span style="background-color:#FFEB3B;color:#000000;'
            f'padding:2px 6px;border-radius:3px;font-weight:600">{label}</span>'
        )
    return label


def render_screening_table_lines(screening: ScreeningResult) -> list[str]:
    """Markdown screening table with colored sensor names for alert/alarm."""
    lines = [
        "| Sensor | RMS (m/s²) | Baseline | Ratio | Status |",
        "|--------|------------|----------|-------|--------|",
    ]
    for sensor_id in SENSOR_IDS:
        row = screening.sensors.get(sensor_id)
        if not row:
            continue
        ratio = f"{row.ratio_to_baseline:.2f}×" if row.ratio_to_baseline else "—"
        baseline = f"{row.baseline_rms:.4f}" if row.baseline_rms else "—"
        lines.append(
            f"| {format_sensor_label(sensor_id, row.status)} | {row.rms:.4f} | "
            f"{baseline} | {ratio} | {format_status_label(row.status)} |"
        )
    lines.extend(
        [
            "",
            f"**Alarm sensors:** {', '.join(screening.alarm_sensors) or 'none'}  ",
            f"**Alert sensors:** {', '.join(screening.alert_sensors) or 'none'}  ",
            "",
        ]
    )
    return lines


def embed_png_in_markdown(
    png_path: Path,
    *,
    alt: str = "Sensor map — yellow = alert, red = alarm",
    width: int = 900,
) -> str:
    """Inline PNG as base64 so the report .md is self-contained."""
    encoded = base64.b64encode(png_path.read_bytes()).decode("ascii")
    return (
        f'<img src="data:image/png;base64,{encoded}" '
        f'alt="{alt}" width="{width}" />'
    )


def render_sensor_map_section(sensor_map_path: Path | None) -> list[str]:
    if sensor_map_path is None or not sensor_map_path.is_file():
        return []
    return [
        "## Sensor locations (screening status)",
        "",
        embed_png_in_markdown(sensor_map_path),
        "",
        "_Healthy/normal sensors: grey regions unchanged; alert = yellow, alarm = red._",
        "",
    ]


def generate_annotated_sensor_diagram(
    screening: ScreeningResult,
    output_path: Path,
    *,
    base_image: Path | None = None,
) -> Path | None:
    """
    Color grey sensor-mount regions on the tagged Figure 5 diagram.

    Alert sensors: yellow fill in grey region only. Alarm sensors: red fill.
    Healthy sensors keep the default grey markup.
    """
    try:
        from PIL import Image
    except ImportError:
        return None

    base = base_image or BASE_DIAGRAM
    if not base.is_file():
        return None

    layout = _load_layout()
    ref_w, ref_h = layout["reference_size"]

    image = Image.open(base).convert("RGBA")
    width, height = image.size
    if abs(width - ref_w) > LAYOUT_SIZE_TOLERANCE_PX or abs(height - ref_h) > LAYOUT_SIZE_TOLERANCE_PX:
        logger.warning(
            "Sensor layout reference_size [%s, %s] does not match base image %sx%s; "
            "skipping annotated sensor map.",
            ref_w,
            ref_h,
            width,
            height,
        )
        return None

    try:
        pixel_map = load_sensor_pixel_map()
    except (FileNotFoundError, RuntimeError, ValueError) as exc:
        logger.warning("Could not load grey sensor regions: %s", exc)
        return None

    for sensor_id in SENSOR_IDS:
        row = screening.sensors.get(sensor_id)
        if not row:
            continue
        fill = _status_fill(row.status)
        if fill is None:
            continue
        pixels = pixel_map.get(sensor_id, [])
        if pixels:
            fill_grey_pixels(image, pixels, fill)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    image.convert("RGB").save(output_path, format="PNG")
    return output_path

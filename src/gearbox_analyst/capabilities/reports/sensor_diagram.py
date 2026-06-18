"""Annotate NREL sensor location diagram with screening alert/alarm highlights."""

from __future__ import annotations

import base64
import json
from pathlib import Path

from src.gearbox_analyst.domain.constants import PROJECT_ROOT, SENSOR_IDS
from src.gearbox_analyst.domain.models import EvidenceStatus
from src.gearbox_analyst.capabilities.screening.screening import ScreeningResult

BASE_DIAGRAM = (
    PROJECT_ROOT / "docs" / "assets" / "nrel_grc_sensors" / "figure_05_sensor_locations_page6.png"
)
LAYOUT_PATH = BASE_DIAGRAM.parent / "sensor_annotation_layout.json"

ALERT_FILL = (255, 235, 59, 140)  # yellow
ALERT_LABEL = (255, 235, 59, 255)
ALARM_FILL = (244, 67, 54, 140)  # red
ALARM_LABEL = (244, 67, 54, 255)
ALARM_TEXT = (255, 255, 255, 255)
NORMAL_TEXT = (0, 0, 0, 255)


def _load_layout() -> dict:
    if not LAYOUT_PATH.is_file():
        raise FileNotFoundError(f"Sensor layout not found: {LAYOUT_PATH}")
    return json.loads(LAYOUT_PATH.read_text(encoding="utf-8"))


def _scale_box(
    box: list[int],
    ref_w: int,
    ref_h: int,
    width: int,
    height: int,
) -> tuple[int, int, int, int]:
    x, y, w, h = box
    sx = width / ref_w
    sy = height / ref_h
    return (int(x * sx), int(y * sy), int((x + w) * sx), int((y + h) * sy))


def _status_style(status: EvidenceStatus) -> tuple[tuple[int, int, int, int] | None, tuple[int, int, int, int], tuple[int, int, int, int]]:
    if status == EvidenceStatus.ALARM:
        return ALARM_FILL, ALARM_LABEL, ALARM_TEXT
    if status == EvidenceStatus.ALERT:
        return ALERT_FILL, ALERT_LABEL, NORMAL_TEXT
    return None, (0, 0, 0, 0), NORMAL_TEXT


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
        "_Healthy/normal sensors: black labels, no region highlight._",
        "",
    ]


def generate_annotated_sensor_diagram(
    screening: ScreeningResult,
    output_path: Path,
    *,
    base_image: Path | None = None,
) -> Path | None:
    """
    Draw alert (yellow) and alarm (red) overlays on the NREL Figure 5 diagram.

    Healthy sensors keep default diagram appearance (no region fill).
    """
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        return None

    base = base_image or BASE_DIAGRAM
    if not base.is_file():
        return None

    layout = _load_layout()
    ref_w, ref_h = layout["reference_size"]
    sensors_layout = layout["sensors"]
    photo_regions = layout.get("photo_regions", {})

    image = Image.open(base).convert("RGBA")
    width, height = image.size
    overlay = Image.new("RGBA", image.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    try:
        font = ImageFont.truetype("arial.ttf", 18)
    except OSError:
        try:
            font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 18)
        except OSError:
            font = ImageFont.load_default()

    for sensor_id in SENSOR_IDS:
        row = screening.sensors.get(sensor_id)
        if not row:
            continue
        region_fill, label_fill, text_color = _status_style(row.status)
        if region_fill is None:
            continue

        sensor_cfg = sensors_layout.get(sensor_id, {})
        if "region" in sensor_cfg:
            box = _scale_box(sensor_cfg["region"], ref_w, ref_h, width, height)
            draw.rectangle(box, fill=region_fill)
        if sensor_id in photo_regions:
            box = _scale_box(photo_regions[sensor_id], ref_w, ref_h, width, height)
            draw.rectangle(box, fill=region_fill)

        if "label" in sensor_cfg:
            lx0, ly0, lx1, ly1 = _scale_box(
                sensor_cfg["label"], ref_w, ref_h, width, height
            )
            draw.rectangle((lx0, ly0, lx1, ly1), fill=label_fill)
            text = sensor_id
            bbox = draw.textbbox((0, 0), text, font=font)
            tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
            tx = lx0 + max(0, (lx1 - lx0 - tw) // 2)
            ty = ly0 + max(0, (ly1 - ly0 - th) // 2)
            draw.text((tx, ty), text, fill=text_color, font=font)

    composed = Image.alpha_composite(image, overlay)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    composed.convert("RGB").save(output_path, format="PNG")
    return output_path

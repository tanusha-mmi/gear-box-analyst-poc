"""PDF-derived calibration for NREL Figure 5 sensor diagram overlays."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import fitz

from src.gearbox_analyst.domain.constants import PROJECT_ROOT, SENSOR_IDS

SENSOR_ASSETS_DIR = PROJECT_ROOT / "docs" / "assets" / "nrel_grc_sensors"
DEFAULT_PDF = SENSOR_ASSETS_DIR / "NREL_GRC_Vibration_Benchmarking_Datasets.pdf"
FULL_PAGE_PNG = SENSOR_ASSETS_DIR / "figure_05_sensor_locations_page6.png"
CROP_PNG = SENSOR_ASSETS_DIR / "figure_05_sensor_diagram_crop.png"
LAYOUT_PATH = SENSOR_ASSETS_DIR / "sensor_annotation_layout.json"

FIGURE_PAGE = 6  # 1-based PDF page for Figure 5
RENDER_SCALE = 2
CAPTION_Y_THRESHOLD_PT = 450.0
LABEL_PADDING_PX = 8
REGION_PADDING_PX = 45


def resolve_pdf_path(pdf_path: Path | None = None) -> Path:
    if pdf_path is not None and pdf_path.is_file():
        return pdf_path
    if DEFAULT_PDF.is_file():
        return DEFAULT_PDF
    fallback = Path.home() / "Downloads" / "Vibration Condition Monitoring Benchmarking Datasets (1).pdf"
    if fallback.is_file():
        return fallback
    raise FileNotFoundError(
        "NREL PDF not found. Run scripts/extract_nrel_sensor_images.py first "
        f"or pass a PDF path. Checked: {DEFAULT_PDF}, {fallback}"
    )


def _is_diagram_image(width: int, height: int) -> bool:
    return width > 600 and width > height * 1.3


def compute_diagram_crop_rect(page: fitz.Page) -> fitz.Rect:
    """Union bbox of schematic/section images on Figure 5 (excludes install photos)."""
    union: fitz.Rect | None = None
    for img in page.get_images(full=True):
        info = page.parent.extract_image(img[0])
        width, height = info["width"], info["height"]
        for rect in page.get_image_rects(img[0]):
            if rect.y1 >= CAPTION_Y_THRESHOLD_PT:
                continue
            if _is_diagram_image(width, height) or height > 250:
                union = rect if union is None else union | rect
    if union is None:
        raise RuntimeError("Could not find diagram crop region on Figure 5 page")
    return union


def find_sensor_label_rects(page: fitz.Page) -> dict[str, fitz.Rect]:
    """Return diagram label bboxes for AN3–AN10 (exclude caption text)."""
    labels: dict[str, fitz.Rect] = {}
    for sensor_id in SENSOR_IDS:
        hits = [r for r in page.search_for(sensor_id) if r.y1 < CAPTION_Y_THRESHOLD_PT]
        if not hits:
            raise RuntimeError(f"No diagram label found for {sensor_id} on page {FIGURE_PAGE}")
        if len(hits) > 1:
            hits.sort(key=lambda r: (r.y0, r.x0))
        labels[sensor_id] = hits[0]
    return labels


def _pdf_rect_to_px(rect: fitz.Rect, scale: int = RENDER_SCALE) -> tuple[int, int, int, int]:
    return (
        int(rect.x0 * scale),
        int(rect.y0 * scale),
        int((rect.x1 - rect.x0) * scale),
        int((rect.y1 - rect.y0) * scale),
    )


def _to_crop_local(
    box: tuple[int, int, int, int],
    crop_origin: tuple[int, int],
) -> list[int]:
    x, y, w, h = box
    cx, cy = crop_origin
    return [x - cx, y - cy, w, h]


def _expand_box(
    box: list[int],
    padding: int,
    max_w: int,
    max_h: int,
) -> list[int]:
    x, y, w, h = box
    x0 = max(0, x - padding)
    y0 = max(0, y - padding)
    x1 = min(max_w, x + w + padding)
    y1 = min(max_h, y + h + padding)
    return [x0, y0, x1 - x0, y1 - y0]


def build_layout_from_pdf(pdf_path: Path | None = None) -> dict[str, Any]:
    pdf = resolve_pdf_path(pdf_path)
    doc = fitz.open(pdf)
    page = doc[FIGURE_PAGE - 1]
    crop_rect = compute_diagram_crop_rect(page)
    label_rects = find_sensor_label_rects(page)
    doc.close()

    crop_origin_px = (int(crop_rect.x0 * RENDER_SCALE), int(crop_rect.y0 * RENDER_SCALE))
    crop_size_px = (
        int(crop_rect.width * RENDER_SCALE),
        int(crop_rect.height * RENDER_SCALE),
    )

    sensors: dict[str, dict[str, list[int]]] = {}
    for sensor_id, pdf_rect in label_rects.items():
        page_box = _pdf_rect_to_px(pdf_rect)
        local = _to_crop_local(page_box, crop_origin_px)
        label = _expand_box(local, LABEL_PADDING_PX, crop_size_px[0], crop_size_px[1])
        region = _expand_box(local, REGION_PADDING_PX, crop_size_px[0], crop_size_px[1])
        sensors[sensor_id] = {"label": label, "region": region}

    return {
        "reference_size": list(crop_size_px),
        "source": {
            "pdf": str(pdf.resolve()),
            "pdf_page": FIGURE_PAGE,
            "crop_rect_pdf": [
                round(crop_rect.x0, 2),
                round(crop_rect.y0, 2),
                round(crop_rect.width, 2),
                round(crop_rect.height, 2),
            ],
            "render_scale": RENDER_SCALE,
        },
        "sensors": sensors,
    }


def write_crop_png(
    layout: dict[str, Any] | None = None,
    *,
    full_page_png: Path = FULL_PAGE_PNG,
    output_path: Path = CROP_PNG,
) -> Path:
    if not full_page_png.is_file():
        raise FileNotFoundError(f"Full page render not found: {full_page_png}")

    if layout is None:
        layout = build_layout_from_pdf()

    crop = layout["source"]["crop_rect_pdf"]
    scale = layout["source"]["render_scale"]
    x0 = int(crop[0] * scale)
    y0 = int(crop[1] * scale)
    x1 = int((crop[0] + crop[2]) * scale)
    y1 = int((crop[1] + crop[3]) * scale)

    from PIL import Image

    image = Image.open(full_page_png)
    cropped = image.crop((x0, y0, x1, y1))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    cropped.save(output_path, format="PNG")
    return output_path


def write_layout_json(
    layout: dict[str, Any],
    output_path: Path = LAYOUT_PATH,
) -> Path:
    output_path.write_text(json.dumps(layout, indent=2) + "\n", encoding="utf-8")
    return output_path


def write_debug_png(
    layout: dict[str, Any],
    output_path: Path,
    *,
    crop_png: Path = CROP_PNG,
) -> Path:
    from PIL import Image, ImageDraw

    if not crop_png.is_file():
        write_crop_png(layout, output_path=crop_png)

    image = Image.open(crop_png).convert("RGBA")
    draw = ImageDraw.Draw(image)
    for sensor_id, cfg in layout["sensors"].items():
        lx, ly, lw, lh = cfg["label"]
        rx, ry, rw, rh = cfg["region"]
        draw.rectangle((rx, ry, rx + rw, ry + rh), outline=(0, 120, 255, 255), width=2)
        draw.rectangle((lx, ly, lx + lw, ly + lh), outline=(0, 200, 0, 255), width=2)
        draw.text((lx, ly - 14), sensor_id, fill=(200, 0, 0, 255))

    output_path.parent.mkdir(parents=True, exist_ok=True)
    image.convert("RGB").save(output_path, format="PNG")
    return output_path


def calibrate_assets(
    pdf_path: Path | None = None,
    *,
    debug_path: Path | None = None,
) -> dict[str, Any]:
    """Regenerate layout JSON and diagram crop PNG from the NREL PDF."""
    layout = build_layout_from_pdf(pdf_path)
    write_layout_json(layout)
    write_crop_png(layout)
    if debug_path is not None:
        write_debug_png(layout, debug_path)
    return layout


def validate_layout(layout: dict[str, Any] | None = None, crop_png: Path = CROP_PNG) -> None:
    if layout is None:
        layout = json.loads(LAYOUT_PATH.read_text(encoding="utf-8"))

    ref_w, ref_h = layout["reference_size"]
    sensors = layout["sensors"]
    missing = [sid for sid in SENSOR_IDS if sid not in sensors]
    if missing:
        raise ValueError(f"Layout missing sensors: {missing}")

    for sensor_id in SENSOR_IDS:
        cfg = sensors[sensor_id]
        if "label" not in cfg or "region" not in cfg:
            raise ValueError(f"Sensor {sensor_id} missing label or region")

    if crop_png.is_file():
        from PIL import Image

        img = Image.open(crop_png)
        if abs(img.width - ref_w) > 2 or abs(img.height - ref_h) > 2:
            raise ValueError(
                f"Crop PNG size {img.size} does not match reference_size [{ref_w}, {ref_h}]"
            )

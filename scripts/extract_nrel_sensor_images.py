"""Extract sensor location / identification figures from NREL GRC dataset PDF."""

from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

import fitz

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PDF = Path.home() / "Downloads" / "Vibration Condition Monitoring Benchmarking Datasets (1).pdf"
OUTPUT_DIR = PROJECT_ROOT / "docs" / "assets" / "nrel_grc_sensors"

# Pages (1-based) containing gearbox layout, bearing map, sensor locations, sensor photos
FIGURE_PAGES = {
    3: "figure_02_03_gearbox_internal_views",
    5: "figure_04_bearing_nomenclature",
    6: "figure_05_sensor_locations",
    7: "figure_06_sensor_installations",
}

MIN_PHOTO_PIXELS = 30_000  # individual sensor install photos
MIN_PHOTO_HEIGHT = 200

# Embedded image order on PDF pages 6–7 (NREL Figure 5–6 photo strips)
PAGE6_SENSOR_PHOTOS = ("AN3", "AN4", "AN5", "AN6")
PAGE7_SENSOR_PHOTOS = ("AN7", "AN8", "AN9", "AN10")


def _clear_previous_assets(output_dir: Path) -> None:
    if not output_dir.is_dir():
        return
    for path in output_dir.iterdir():
        if path.name in {"README.md"}:
            continue
        if path.is_file():
            path.unlink()


def extract_pdf_assets(pdf_path: Path, output_dir: Path) -> dict:
    output_dir.mkdir(parents=True, exist_ok=True)
    _clear_previous_assets(output_dir)
    manifest: dict = {"source_pdf": str(pdf_path), "figures": [], "embedded_images": []}

    doc = fitz.open(pdf_path)

    # Full-page renders for figure context (best for diagrams spanning the page)
    for page_num, label in FIGURE_PAGES.items():
        page = doc[page_num - 1]
        png_path = output_dir / f"{label}_page{page_num}.png"
        pix = page.get_pixmap(matrix=fitz.Matrix(2, 2), alpha=False)
        pix.save(png_path)
        manifest["figures"].append(
            {
                "file": png_path.name,
                "page": page_num,
                "label": label,
                "type": "page_render",
            }
        )

    def _is_diagram(width: int, height: int) -> bool:
        return width > 600 and width > height * 1.3

    def _is_sensor_photo(width: int, height: int) -> bool:
        return (
            height >= MIN_PHOTO_HEIGHT
            and height >= width * 0.75
            and width * height >= MIN_PHOTO_PIXELS
            and not _is_diagram(width, height)
        )

    # Wide embedded diagrams (sensor location schematics on page 6)
    page6 = doc[5]
    for index, img in enumerate(page6.get_images(full=True)):
        info = doc.extract_image(img[0])
        width, height = info["width"], info["height"]
        if not _is_diagram(width, height):
            continue
        ext = info["ext"]
        out_name = f"figure_05_diagram_embed_{index:02d}_{width}x{height}.{ext}"
        (output_dir / out_name).write_bytes(info["image"])
        manifest["embedded_images"].append(
            {
                "file": out_name,
                "page": 6,
                "width": width,
                "height": height,
                "type": "diagram_embed",
            }
        )

    # Individual sensor installation photos (pages 6–7)
    photo_sets = [
        (6, PAGE6_SENSOR_PHOTOS),
        (7, PAGE7_SENSOR_PHOTOS),
    ]
    for page_num, labels in photo_sets:
        page = doc[page_num - 1]
        candidates: list[tuple[int, str, bytes]] = []
        for index, img in enumerate(page.get_images(full=True)):
            info = doc.extract_image(img[0])
            width, height = info["width"], info["height"]
            area = width * height
            if not _is_sensor_photo(width, height):
                continue
            candidates.append((index, info["ext"], info["image"]))
        candidates.sort(key=lambda row: row[0])
        for label, (_idx, ext, data) in zip(labels, candidates, strict=False):
            out_name = f"sensor_{label}_installation.{ext}"
            (output_dir / out_name).write_bytes(data)
            manifest["embedded_images"].append(
                {
                    "file": out_name,
                    "page": page_num,
                    "sensor": label,
                    "type": "sensor_photo",
                }
            )

        # Page 7 may embed AN7–AN10 as one horizontal photo strip
        if page_num == 7 and len(candidates) < len(labels):
            for index, img in enumerate(page.get_images(full=True)):
                info = doc.extract_image(img[0])
                width, height = info["width"], info["height"]
                if width > height * 1.5 and width * height >= MIN_PHOTO_PIXELS:
                    out_name = f"sensor_AN7_to_AN10_installation_strip.{info['ext']}"
                    (output_dir / out_name).write_bytes(info["image"])
                    manifest["embedded_images"].append(
                        {
                            "file": out_name,
                            "page": 7,
                            "sensor": "AN7-AN10",
                            "type": "sensor_photo_strip",
                        }
                    )
                    break

    # Copy source PDF for reference
    pdf_copy = output_dir / "NREL_GRC_Vibration_Benchmarking_Datasets.pdf"
    if pdf_path.resolve() != pdf_copy.resolve():
        shutil.copy2(pdf_path, pdf_copy)

    manifest_path = output_dir / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    doc.close()

    _calibrate_sensor_layout(pdf_path, output_dir)
    return manifest


def _calibrate_sensor_layout(pdf_path: Path, output_dir: Path) -> None:
    """Regenerate diagram crop PNG and overlay layout from the source PDF."""
    if str(PROJECT_ROOT) not in sys.path:
        sys.path.insert(0, str(PROJECT_ROOT))
    import importlib.util

    path = (
        PROJECT_ROOT
        / "src/gearbox_analyst/capabilities/reports/sensor_layout_calibration.py"
    )
    spec = importlib.util.spec_from_file_location("sensor_layout_calibration", path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load calibration module from {path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    mod.calibrate_assets(pdf_path)
    mod.validate_layout()


def main() -> int:
    pdf_path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_PDF
    if not pdf_path.is_file():
        print(f"PDF not found: {pdf_path}", file=sys.stderr)
        return 1

    manifest = extract_pdf_assets(pdf_path, OUTPUT_DIR)
    print(f"Wrote assets to {OUTPUT_DIR}")
    print(f"  Page renders: {len(manifest['figures'])}")
    print(f"  Embedded images: {len(manifest['embedded_images'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

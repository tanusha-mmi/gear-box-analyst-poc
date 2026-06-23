"""Tests for sensor diagram annotation and markdown highlighting."""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path

from PIL import Image

from src.gearbox_analyst.capabilities.reports.sensor_diagram import (
    BASE_DIAGRAM,
    LAYOUT_PATH,
    embed_png_in_markdown,
    format_sensor_label,
    generate_annotated_sensor_diagram,
    render_screening_table_lines,
    render_sensor_map_section,
)
from src.gearbox_analyst.capabilities.screening.screening import ScreeningResult, SensorScreening
from src.gearbox_analyst.domain.constants import PROJECT_ROOT, SENSOR_IDS
from src.gearbox_analyst.domain.models import EvidenceStatus


def _load_calibration_module():
    path = (
        PROJECT_ROOT
        / "src/gearbox_analyst/capabilities/reports/sensor_layout_calibration.py"
    )
    spec = importlib.util.spec_from_file_location("sensor_layout_calibration", path)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _screening() -> ScreeningResult:
    return ScreeningResult(
        source_path=Path("D1.mat"),
        sensors={
            "AN3": SensorScreening(
                "AN3", 2.8, 1.1, 1.65, 2.2, EvidenceStatus.ALARM, 2.54
            ),
            "AN4": SensorScreening(
                "AN4", 2.9, 1.9, 2.85, 3.8, EvidenceStatus.ALERT, 1.52
            ),
            "AN5": SensorScreening(
                "AN5", 1.5, 1.7, 2.55, 3.4, EvidenceStatus.NORMAL, 0.88
            ),
        },
    )


def test_format_sensor_label_alert_and_alarm() -> None:
    assert "FFEB3B" in format_sensor_label("AN4", EvidenceStatus.ALERT)
    assert "F44336" in format_sensor_label("AN3", EvidenceStatus.ALARM)
    assert format_sensor_label("AN5", EvidenceStatus.NORMAL) == "AN5"


def test_render_screening_table_uses_html_labels() -> None:
    lines = render_screening_table_lines(_screening())
    text = "\n".join(lines)
    assert "FFEB3B" in text
    assert "F44336" in text
    assert "| AN5 |" in text


def test_generate_annotated_sensor_diagram(tmp_path: Path) -> None:
    out = tmp_path / "map.png"
    result = generate_annotated_sensor_diagram(_screening(), out)
    assert result is not None
    assert out.is_file()
    assert out.stat().st_size > 10_000


def test_embed_png_in_markdown(tmp_path: Path) -> None:
    png = tmp_path / "tiny.png"
    png.write_bytes(
        b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01"
        b"\x00\x00\x00\x01\x08\x06\x00\x00\x00\x1f\x15\xc4\x89"
        b"\x00\x00\x00\nIDATx\x9cc\x00\x01\x00\x00\x05\x00\x01"
        b"\r\n-\xb4\x00\x00\x00\x00IEND\xaeB`\x82"
    )
    html = embed_png_in_markdown(png)
    assert html.startswith('<img src="data:image/png;base64,')
    section = render_sensor_map_section(png)
    assert "data:image/png;base64," in "\n".join(section)


def test_layout_reference_size_matches_crop() -> None:
    cal = _load_calibration_module()
    layout = json.loads(LAYOUT_PATH.read_text(encoding="utf-8"))
    cal.validate_layout(layout)
    assert BASE_DIAGRAM.is_file()
    ref_w, ref_h = layout["reference_size"]
    with Image.open(BASE_DIAGRAM) as img:
        assert abs(img.width - ref_w) <= 2
        assert abs(img.height - ref_h) <= 2


def test_all_sensors_present_in_layout() -> None:
    layout = json.loads(LAYOUT_PATH.read_text(encoding="utf-8"))
    for sensor_id in SENSOR_IDS:
        cfg = layout["sensors"][sensor_id]
        assert "label" in cfg
        assert "region" in cfg


def test_layout_matches_pdf_labels() -> None:
    cal = _load_calibration_module()
    expected = cal.build_layout_from_pdf()
    on_disk = json.loads(LAYOUT_PATH.read_text(encoding="utf-8"))
    for sensor_id in SENSOR_IDS:
        exp_label = expected["sensors"][sensor_id]["label"]
        act_label = on_disk["sensors"][sensor_id]["label"]
        for exp, act in zip(exp_label, act_label):
            assert abs(exp - act) <= 3, f"{sensor_id} label mismatch: {exp_label} vs {act_label}"


def test_generate_produces_colored_overlays(tmp_path: Path) -> None:
    out = tmp_path / "map.png"
    generate_annotated_sensor_diagram(_screening(), out)
    with Image.open(BASE_DIAGRAM) as base:
        base_px = base.convert("RGBA").load()
    with Image.open(out) as annotated:
        ann_px = annotated.convert("RGBA").load()

    from src.gearbox_analyst.capabilities.reports.sensor_grey_regions import (
        load_sensor_pixel_map,
    )

    pixel_map = load_sensor_pixel_map()

    def region_changed(pixels: list[tuple[int, int]]) -> bool:
        for x, y in pixels[:: max(1, len(pixels) // 20)]:
            if ann_px[x, y] != base_px[x, y]:
                return True
        return False

    assert region_changed(pixel_map["AN3"])
    assert region_changed(pixel_map["AN4"])
    assert not region_changed(pixel_map.get("AN5", []))


def test_generate_skips_on_layout_size_mismatch(tmp_path: Path) -> None:
    bad_base = tmp_path / "wrong_size.png"
    Image.new("RGB", (100, 100), color="white").save(bad_base)
    out = tmp_path / "map.png"
    assert generate_annotated_sensor_diagram(_screening(), out, base_image=bad_base) is None
    assert not out.is_file()

"""Tests for sensor diagram annotation and markdown highlighting."""

from __future__ import annotations

from pathlib import Path

from src.gearbox_analyst.capabilities.reports.sensor_diagram import (
    embed_png_in_markdown,
    format_sensor_label,
    generate_annotated_sensor_diagram,
    render_screening_table_lines,
    render_sensor_map_section,
)
from src.gearbox_analyst.capabilities.screening.screening import ScreeningResult, SensorScreening
from src.gearbox_analyst.domain.models import EvidenceStatus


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

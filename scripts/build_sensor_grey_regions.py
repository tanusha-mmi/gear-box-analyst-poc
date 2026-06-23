"""Build sensor_grey_index.png from tag vs clean diagram diff."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.gearbox_analyst.capabilities.reports.sensor_grey_regions import (  # noqa: E402
    CLEAN_DIAGRAM,
    GREY_INDEX_PATH,
    LAYOUT_PATH,
    TAG_DIAGRAM,
    build_sensor_pixel_map,
    write_grey_index_png,
)
from src.gearbox_analyst.domain.constants import SENSOR_IDS  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description="Build per-sensor grey region index for diagram overlays.")
    parser.add_argument("--tag", type=Path, default=TAG_DIAGRAM)
    parser.add_argument("--clean", type=Path, default=CLEAN_DIAGRAM)
    parser.add_argument("--output", type=Path, default=GREY_INDEX_PATH)
    parser.add_argument("--layout", type=Path, default=LAYOUT_PATH)
    args = parser.parse_args()

    pixel_map = build_sensor_pixel_map(args.tag, args.clean, args.layout)
    write_grey_index_png(pixel_map, args.output)

    summary = {sid: len(pixel_map[sid]) for sid in SENSOR_IDS}
    print(f"Wrote {args.output}")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

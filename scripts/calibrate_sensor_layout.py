"""Generate sensor_annotation_layout.json and diagram crop from NREL PDF."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))


def _load_calibration_module():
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
    return mod


_cal = _load_calibration_module()
build_layout_from_pdf = _cal.build_layout_from_pdf
calibrate_assets = _cal.calibrate_assets
validate_layout = _cal.validate_layout
LAYOUT_PATH = _cal.LAYOUT_PATH
CROP_PNG = _cal.CROP_PNG


def main() -> int:
    parser = argparse.ArgumentParser(description="Calibrate sensor diagram overlay layout from PDF.")
    parser.add_argument("pdf", nargs="?", type=Path, help="Path to NREL benchmarking PDF")
    parser.add_argument(
        "--debug",
        type=Path,
        metavar="PNG",
        help="Write debug overlay PNG (green=label, blue=region)",
    )
    parser.add_argument(
        "--verify-only",
        action="store_true",
        help="Validate existing layout against PDF-derived anchors; do not write files",
    )
    args = parser.parse_args()

    if args.verify_only:
        layout = build_layout_from_pdf(args.pdf)
        existing = LAYOUT_PATH.read_text(encoding="utf-8")
        import json

        on_disk = json.loads(existing)
        validate_layout(on_disk)
        for sensor_id, cfg in layout["sensors"].items():
            expected = cfg["label"]
            actual = on_disk["sensors"][sensor_id]["label"]
            for i, (exp, act) in enumerate(zip(expected, actual)):
                if abs(exp - act) > 3:
                    print(
                        f"Mismatch {sensor_id} label[{i}]: expected {exp}, on-disk {act}",
                        file=sys.stderr,
                    )
                    return 1
        print(f"Layout OK: {LAYOUT_PATH}")
        print(f"Crop PNG: {CROP_PNG}")
        return 0

    layout = calibrate_assets(args.pdf, debug_path=args.debug)
    validate_layout(layout)
    print(f"Wrote {LAYOUT_PATH}")
    print(f"Wrote {CROP_PNG}")
    print(f"Reference size: {layout['reference_size']}")
    if args.debug:
        print(f"Wrote debug overlay: {args.debug}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

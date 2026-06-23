"""Re-queue integrated research PDFs into inbox for re-compile."""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from src.gearbox_analyst.domain.constants import (
    KNOWLEDGE_DIR,
    RESEARCH_INBOX_DIR,
    RESEARCH_INTEGRATED_DIR,
)

MANIFEST_PATH = KNOWLEDGE_DIR / "manifest.json"


def requeue(filenames: list[str]) -> None:
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    RESEARCH_INBOX_DIR.mkdir(parents=True, exist_ok=True)

    for name in filenames:
        src = RESEARCH_INTEGRATED_DIR / name
        if not src.is_file():
            raise FileNotFoundError(f"Not in integrated/: {name}")
        shutil.copy2(src, RESEARCH_INBOX_DIR / name)
        manifest.get("research_inventory", {}).pop(name, None)
        manifest.get("compiled_sources", {}).pop(name, None)
        print(f"Re-queued: {name}")

    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"Updated {MANIFEST_PATH}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("filenames", nargs="+", help="PDF filenames in docs/research/integrated/")
    args = parser.parse_args()
    requeue(args.filenames)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

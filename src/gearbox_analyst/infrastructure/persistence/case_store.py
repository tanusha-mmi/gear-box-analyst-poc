"""Persist investigation cases to case_store/."""

from __future__ import annotations

import json
from pathlib import Path

from src.gearbox_analyst.domain.case import CaseState
from src.gearbox_analyst.domain.serialization import case_to_dict
from src.gearbox_analyst.domain.constants import PROJECT_ROOT

CASE_STORE_DIR = PROJECT_ROOT / "case_store"


class CaseStore:
    def __init__(self, root: Path | None = None) -> None:
        self.root = root or CASE_STORE_DIR
        self.root.mkdir(parents=True, exist_ok=True)

    def path_for(self, case_id: str) -> Path:
        return self.root / f"{case_id}.json"

    def save(self, case: CaseState) -> Path:
        path = self.path_for(case.case_id)
        path.write_text(
            json.dumps(case_to_dict(case), indent=2) + "\n",
            encoding="utf-8",
        )
        return path

    def list_cases(self) -> list[dict[str, str]]:
        rows: list[dict[str, str]] = []
        for path in sorted(self.root.glob("*.json"), key=lambda p: p.stat().st_mtime, reverse=True):
            data = json.loads(path.read_text(encoding="utf-8"))
            rows.append(
                {
                    "case_id": data.get("case_id", path.stem),
                    "status": data.get("status", "unknown"),
                    "recording": (data.get("recording_paths") or ["?"])[0],
                    "path": str(path),
                }
            )
        return rows

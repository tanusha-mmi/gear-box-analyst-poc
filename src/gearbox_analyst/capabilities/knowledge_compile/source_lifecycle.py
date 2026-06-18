"""Research source folders: inbox → staged (compiled) → integrated (published)."""

from __future__ import annotations

import hashlib
import shutil
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from src.gearbox_analyst.domain.constants import (
    RESEARCH_INBOX_DIR,
    RESEARCH_INTEGRATED_DIR,
    RESEARCH_STAGED_DIR,
)

SourceStatus = str  # "inbox" | "staged" | "integrated"
INBOX_EXTENSIONS = (".md", ".pdf")


@dataclass(frozen=True)
class ResearchSourceRecord:
    name: str
    content_hash: str
    status: SourceStatus
    path: Path
    proposal_id: str | None = None
    knowledge_version: str | None = None


def file_hash(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def ensure_research_dirs() -> None:
    for directory in (RESEARCH_INBOX_DIR, RESEARCH_STAGED_DIR, RESEARCH_INTEGRATED_DIR):
        directory.mkdir(parents=True, exist_ok=True)


def _iter_source_files(root: Path) -> list[Path]:
    if not root.is_dir():
        return []
    files: list[Path] = []
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if path.suffix.lower() not in INBOX_EXTENSIONS:
            continue
        if path.name.lower() == "readme.md":
            continue
        files.append(path)
    return files


def list_inbox_files() -> list[Path]:
    ensure_research_dirs()
    return _iter_source_files(RESEARCH_INBOX_DIR)


def list_staged_files() -> list[Path]:
    ensure_research_dirs()
    return _iter_source_files(RESEARCH_STAGED_DIR)


def list_integrated_files() -> list[Path]:
    ensure_research_dirs()
    return _iter_source_files(RESEARCH_INTEGRATED_DIR)


def proposal_id_for_staged_path(path: Path) -> str | None:
    try:
        rel = path.relative_to(RESEARCH_STAGED_DIR)
    except ValueError:
        return None
    parts = rel.parts
    if len(parts) >= 2:
        return parts[0]
    return None


def locate_source_file(name: str) -> Path | None:
    """Find a research source by filename across inbox, staged, and integrated."""
    ensure_research_dirs()
    candidates = (
        RESEARCH_INBOX_DIR / name,
        RESEARCH_INTEGRATED_DIR / name,
    )
    for path in candidates:
        if path.is_file():
            return path
    for path in list_staged_files():
        if path.name == name:
            return path
    return None


def move_to_staged(source: Path, proposal_id: str) -> Path:
    """Move a compiled inbox file into docs/research/staged/{proposal_id}/."""
    ensure_research_dirs()
    dest_dir = RESEARCH_STAGED_DIR / proposal_id
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / source.name
    if dest.resolve() == source.resolve():
        return dest
    if dest.is_file():
        dest.unlink()
    shutil.move(str(source), str(dest))
    return dest


def promote_to_integrated(
    name: str,
    *,
    proposal_id: str | None = None,
) -> Path | None:
    """Move a source from inbox or staged into docs/research/integrated/."""
    ensure_research_dirs()
    src = locate_source_file(name)
    if src is None and proposal_id:
        candidate = RESEARCH_STAGED_DIR / proposal_id / name
        if candidate.is_file():
            src = candidate
    if src is None:
        return None

    dest = RESEARCH_INTEGRATED_DIR / name
    if dest.is_file() and dest.resolve() != src.resolve():
        src.unlink()
        return dest
    if dest.resolve() != src.resolve():
        shutil.move(str(src), str(dest))
    return dest


def inventory_entry(
    *,
    content_hash: str,
    status: SourceStatus,
    proposal_id: str | None = None,
    knowledge_version: str | None = None,
) -> dict[str, Any]:
    return {
        "content_hash": content_hash,
        "status": status,
        "proposal_id": proposal_id,
        "knowledge_version": knowledge_version,
        "updated_at": datetime.now(timezone.utc).isoformat(),
    }


def records_from_inventory(
    inventory: dict[str, dict[str, Any]],
) -> list[ResearchSourceRecord]:
    records: list[ResearchSourceRecord] = []
    seen: set[str] = set()

    def add_record(path: Path, status: SourceStatus, meta: dict[str, Any] | None) -> None:
        name = path.name
        if name in seen:
            return
        seen.add(name)
        meta = meta or {}
        records.append(
            ResearchSourceRecord(
                name=name,
                content_hash=meta.get("content_hash") or file_hash(path),
                status=status,
                path=path,
                proposal_id=meta.get("proposal_id") or proposal_id_for_staged_path(path),
                knowledge_version=meta.get("knowledge_version"),
            )
        )

    for path in list_inbox_files():
        add_record(path, "inbox", inventory.get(path.name))

    for path in list_staged_files():
        add_record(path, "staged", inventory.get(path.name))

    for path in list_integrated_files():
        add_record(path, "integrated", inventory.get(path.name))

    return records

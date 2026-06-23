"""Backup knowledge + research state and reset for from-scratch LLM compile."""

from __future__ import annotations

import json
import shutil
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from src.gearbox_analyst.capabilities.knowledge_compile.asset_schemas import (
    EMPTY_ASSET_BUILDERS,
)
from src.gearbox_analyst.capabilities.knowledge_compile.knowledge_schemas import (
    empty_knowledge_graph,
    empty_reasoning,
)
from src.gearbox_analyst.capabilities.knowledge_compile.manifest import (
    ACTIVE_DIR,
    KNOWLEDGE_FILES,
    PATCHABLE_FILES,
    PROPOSALS_DIR,
    VERSIONS_DIR,
    KnowledgeManifest,
    MANIFEST_PATH,
)
from src.gearbox_analyst.capabilities.knowledge_compile.source_lifecycle import (
    INBOX_EXTENSIONS,
    ensure_research_dirs,
    file_hash,
    list_integrated_files,
    list_inbox_files,
    list_staged_files,
)
from src.gearbox_analyst.domain.constants import (
    KNOWLEDGE_DIR,
    RESEARCH_DIR,
    RESEARCH_INBOX_DIR,
    RESEARCH_INTEGRATED_DIR,
    RESEARCH_STAGED_DIR,
)

BACKUP_ROOT = KNOWLEDGE_DIR / "_backup"
BASE_DOCUMENTS_DIR = RESEARCH_DIR / "base-documents"


@dataclass
class ResetResult:
    backup_dir: Path
    inbox_files: int
    messages: list[str]


def _empty_hypothesis_rules() -> dict[str, Any]:
    return {
        "version": "1.0",
        "provenance": "Empty — to be populated by knowledge compile from research sources",
        "confidence_levels": ["low", "medium", "high", "verified"],
        "evidence_weights": {
            "single_sensor_elevated": 0.3,
            "multi_sensor_agreement": 0.6,
            "physics_frequency_match": 0.5,
            "baseline_exceeded": 0.4,
            "teardown_correlation": 0.2,
            "envelope_bearing_peak": 0.7,
            "ser_above_threshold": 0.8,
        },
        "stage_sensor_agreement": {
            "planetary_stage": {"minimum_sensors": 2, "sensors": ["AN3", "AN4", "AN10"]},
            "intermediate_stage": {"minimum_sensors": 1, "sensors": ["AN6"]},
            "high_speed_stage": {"minimum_sensors": 2, "sensors": ["AN7", "AN8", "AN9"]},
            "low_speed_shaft": {"minimum_sensors": 1, "sensors": ["AN5"]},
        },
        "hypothesis_rules": [],
        "disambiguation_matrix": {},
    }


def _empty_gear_failures() -> dict[str, Any]:
    return {
        "version": "1.0",
        "source": "Empty — to be populated by knowledge compile",
        "failure_mode_aliases": {},
        "failure_modes": {},
    }


def _empty_bibliography() -> dict[str, Any]:
    return {
        "version": "1.0",
        "description": "Empty — to be populated by knowledge compile",
        "sources": {},
    }


def _empty_patchable(filename: str) -> dict[str, Any] | None:
    if filename in EMPTY_ASSET_BUILDERS:
        return EMPTY_ASSET_BUILDERS[filename]()
    builders: dict[str, Any] = {
        "knowledge_graph.json": empty_knowledge_graph,
        "reasoning.json": empty_reasoning,
        "hypothesis_rules.json": _empty_hypothesis_rules,
        "gear_failures.json": _empty_gear_failures,
        "sources_bibliography.json": _empty_bibliography,
    }
    builder = builders.get(filename)
    return builder() if builder else None


def _copytree_if_exists(src: Path, dest: Path) -> None:
    if src.is_dir():
        if dest.exists():
            shutil.rmtree(dest)
        shutil.copytree(src, dest)


def _collect_source_paths() -> list[Path]:
    ensure_research_dirs()
    seen_hashes: set[str] = set()
    paths: list[Path] = []

    def add(path: Path) -> None:
        if path.suffix.lower() not in INBOX_EXTENSIONS:
            return
        if path.name.lower() == "readme.md":
            return
        digest = file_hash(path)
        if digest in seen_hashes:
            return
        seen_hashes.add(digest)
        paths.append(path)

    for path in list_inbox_files():
        add(path)
    for path in list_staged_files():
        add(path)
    for path in list_integrated_files():
        add(path)
    if BASE_DOCUMENTS_DIR.is_dir():
        for path in sorted(BASE_DOCUMENTS_DIR.rglob("*")):
            if path.is_file():
                add(path)
    return paths


def _restore_sources_to_inbox(sources: list[Path]) -> int:
    RESEARCH_INBOX_DIR.mkdir(parents=True, exist_ok=True)
    count = 0
    for src in sources:
        if not src.is_file():
            continue
        dest = RESEARCH_INBOX_DIR / src.name
        if dest.is_file() and file_hash(dest) == file_hash(src):
            continue
        if dest.is_file():
            stem = dest.stem
            suffix = dest.suffix
            n = 2
            while dest.is_file():
                dest = RESEARCH_INBOX_DIR / f"{stem} ({n}){suffix}"
                n += 1
        shutil.copy2(src, dest)
        count += 1
    return count


def _clear_staged_and_integrated() -> None:
    for directory in (RESEARCH_STAGED_DIR, RESEARCH_INTEGRATED_DIR):
        if directory.is_dir():
            shutil.rmtree(directory)
        directory.mkdir(parents=True, exist_ok=True)


def reset_knowledge_for_compile(*, dry_run: bool = False) -> ResetResult:
    """
    Backup current knowledge, clear LLM-compiled JSON, reset source inventory,
    and gather all research PDFs into inbox for a from-scratch compile.

    Only ``baselines.json`` is preserved (built from healthy .mat recordings).
    """
    messages: list[str] = []
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H-%M-%S")
    backup_dir = BACKUP_ROOT / timestamp

    sources = _collect_source_paths()
    messages.append(f"Found {len(sources)} unique research source(s) to queue for compile")

    if dry_run:
        messages.append(f"Would backup to {backup_dir}")
        messages.append("Would reset all compile-target knowledge (14 JSON files; baselines preserved)")
        messages.append("Would clear research inventory and restage sources in inbox")
        return ResetResult(backup_dir=backup_dir, inbox_files=len(sources), messages=messages)

    backup_dir.mkdir(parents=True, exist_ok=True)
    _copytree_if_exists(ACTIVE_DIR, backup_dir / "active")
    _copytree_if_exists(VERSIONS_DIR, backup_dir / "versions")
    _copytree_if_exists(PROPOSALS_DIR, backup_dir / "proposals")
    if MANIFEST_PATH.is_file():
        shutil.copy2(MANIFEST_PATH, backup_dir / "manifest.json")
    messages.append(f"Backup saved: {backup_dir}")

    ACTIVE_DIR.mkdir(parents=True, exist_ok=True)
    for filename in PATCHABLE_FILES:
        empty = _empty_patchable(filename)
        if empty is not None:
            path = ACTIVE_DIR / filename
            path.write_text(json.dumps(empty, indent=2) + "\n", encoding="utf-8")
            messages.append(f"Reset {filename}")

    manifest = KnowledgeManifest(
        active_version="v1",
        history=[
            {
                "version": "v1",
                "created_at": datetime.now(timezone.utc).isoformat(),
                "notes": f"Reset for from-scratch compile (backup {timestamp})",
            }
        ],
        compiled_sources={},
        research_inventory={},
        last_eval_pass_rate=1.0,
        last_compile_id=None,
    )
    manifest.save()
    messages.append("Reset manifest (no integrated sources — all PDFs will compile)")

    inbox_count = _restore_sources_to_inbox(sources)
    messages.append(f"Copied {inbox_count} source file(s) into {RESEARCH_INBOX_DIR}")

    _clear_staged_and_integrated()

    preserved = [f for f in KNOWLEDGE_FILES if f not in PATCHABLE_FILES]
    messages.append(
        "Preserved (not LLM-compiled): " + ", ".join(preserved)
    )

    return ResetResult(backup_dir=backup_dir, inbox_files=inbox_count, messages=messages)

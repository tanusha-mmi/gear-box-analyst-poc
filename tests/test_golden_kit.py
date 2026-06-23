"""Tests for golden knowledge kit export, verify, and restore."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

import pytest

from src.gearbox_analyst.capabilities.knowledge_compile.golden_kit import (
    KNOWLEDGE_DIR,
    KNOWLEDGE_FILES,
    export_golden_kit,
    golden_kit_dir,
    restore_golden_kit,
    verify_golden_prerequisites,
)


def test_golden_export_verify_roundtrip() -> None:
    export = export_golden_kit(version="v5")
    assert export.success, export.messages

    verify = verify_golden_prerequisites(version="v5")
    assert verify.ok, verify.errors
    assert not verify.errors

    kit = golden_kit_dir("v5")
    checksums = json.loads((kit / "checksums.json").read_text(encoding="utf-8"))
    assert len(checksums) == len(KNOWLEDGE_FILES)
    assert (kit / "knowledge" / "hypothesis_rules.json").is_file()


def test_golden_restore_rebuilds_active(tmp_path: Path) -> None:
    export = export_golden_kit(version="v5")
    assert export.success

    active_dir = KNOWLEDGE_DIR / "active"
    manifest_path = KNOWLEDGE_DIR / "manifest.json"
    golden_v5_reasoning = (golden_kit_dir("v5") / "knowledge" / "reasoning.json").read_text(encoding="utf-8")
    active_reasoning_path = active_dir / "reasoning.json"
    active_reasoning_path.write_text('{"version": "tampered"}\n', encoding="utf-8")

    backup_dir = tmp_path / "knowledge_backup"
    shutil.copytree(active_dir, backup_dir / "active")
    if manifest_path.is_file():
        shutil.copy2(manifest_path, backup_dir / "manifest.json")

    result = restore_golden_kit(version="v5", skip_eval=True)
    assert result.success, result.messages
    assert active_reasoning_path.read_text(encoding="utf-8") == golden_v5_reasoning
    assert manifest_path.is_file()
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    assert manifest["active_version"] == "v5"

    active_dir.mkdir(parents=True, exist_ok=True)
    shutil.copytree(backup_dir / "active", active_dir, dirs_exist_ok=True)
    if (backup_dir / "manifest.json").is_file():
        shutil.copy2(backup_dir / "manifest.json", manifest_path)

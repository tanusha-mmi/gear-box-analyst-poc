"""Knowledge version manifest — active version, history, compiled source tracking."""

from __future__ import annotations

import json
import re
import shutil
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from src.gearbox_analyst.domain.constants import (
    KNOWLEDGE_DIR,
    RESEARCH_INBOX_DIR,
)

KNOWLEDGE_FILES = (
    "component_registry.json",
    "frequency_reference.json",
    "gear_failures.json",
    "gearbox_damage_history.json",
    "gearbox_kinematics.json",
    "gearbox_structure.json",
    "sensor_locations.json",
    "bearing_catalog.json",
    "analysis_tool_catalog.json",
    "hypothesis_rules.json",
    "sources_bibliography.json",
    "baselines.json",
    "data_loader_metadata.json",
    "knowledge_graph.json",
    "reasoning.json",
)

MANIFEST_PATH = KNOWLEDGE_DIR / "manifest.json"
ACTIVE_DIR = KNOWLEDGE_DIR / "active"
VERSIONS_DIR = KNOWLEDGE_DIR / "versions"
PROPOSALS_DIR = KNOWLEDGE_DIR / "proposals"

PATCHABLE_FILES = frozenset(
    filename for filename in KNOWLEDGE_FILES if filename != "baselines.json"
)


@dataclass
class KnowledgeManifest:
    active_version: str = "v1"
    history: list[dict[str, Any]] = field(default_factory=list)
    compiled_sources: dict[str, str] = field(default_factory=dict)
    research_inventory: dict[str, dict[str, Any]] = field(default_factory=dict)
    last_eval_pass_rate: float = 1.0
    last_compile_id: str | None = None

    @classmethod
    def load(cls, path: Path | None = None) -> KnowledgeManifest:
        path = path or MANIFEST_PATH
        if not path.is_file():
            return cls()
        data = json.loads(path.read_text(encoding="utf-8"))
        compiled_sources = dict(data.get("compiled_sources", {}))
        research_inventory = dict(data.get("research_inventory", {}))
        cls._migrate_compiled_sources(compiled_sources, research_inventory)
        return cls(
            active_version=data.get("active_version", "v1"),
            history=list(data.get("history", [])),
            compiled_sources=compiled_sources,
            research_inventory=research_inventory,
            last_eval_pass_rate=float(data.get("last_eval_pass_rate", 1.0)),
            last_compile_id=data.get("last_compile_id"),
        )

    @staticmethod
    def _migrate_compiled_sources(
        compiled_sources: dict[str, str],
        research_inventory: dict[str, dict[str, Any]],
    ) -> None:
        """Backfill research_inventory from legacy compiled_sources hashes."""
        for name, content_hash in compiled_sources.items():
            existing = research_inventory.get(name)
            if existing and existing.get("content_hash") == content_hash:
                if existing.get("status") != "integrated":
                    existing["status"] = "integrated"
                continue
            research_inventory[name] = {
                "content_hash": content_hash,
                "status": "integrated",
                "proposal_id": existing.get("proposal_id") if existing else None,
                "knowledge_version": existing.get("knowledge_version") if existing else None,
                "updated_at": existing.get("updated_at") if existing else None,
            }

    def is_source_integrated(self, name: str, content_hash: str) -> bool:
        entry = self.research_inventory.get(name)
        return bool(
            entry
            and entry.get("status") == "integrated"
            and entry.get("content_hash") == content_hash
        )

    def record_staged_source(
        self,
        name: str,
        content_hash: str,
        proposal_id: str,
    ) -> None:
        from src.gearbox_analyst.capabilities.knowledge_compile.source_lifecycle import (
            inventory_entry,
        )

        self.research_inventory[name] = inventory_entry(
            content_hash=content_hash,
            status="staged",
            proposal_id=proposal_id,
        )

    def record_integrated_source(
        self,
        name: str,
        content_hash: str,
        *,
        proposal_id: str | None,
        knowledge_version: str,
    ) -> None:
        from src.gearbox_analyst.capabilities.knowledge_compile.source_lifecycle import (
            inventory_entry,
        )

        self.compiled_sources[name] = content_hash
        self.research_inventory[name] = inventory_entry(
            content_hash=content_hash,
            status="integrated",
            proposal_id=proposal_id,
            knowledge_version=knowledge_version,
        )

    def save(self, path: Path | None = None) -> None:
        path = path or MANIFEST_PATH
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            json.dumps(
                {
                    "active_version": self.active_version,
                    "history": self.history,
                    "compiled_sources": self.compiled_sources,
                    "research_inventory": self.research_inventory,
                    "last_eval_pass_rate": self.last_eval_pass_rate,
                    "last_compile_id": self.last_compile_id,
                },
                indent=2,
            )
            + "\n",
            encoding="utf-8",
        )

    def next_version(self) -> str:
        numbers = []
        for entry in self.history:
            match = re.match(r"v(\d+)$", entry.get("version", ""))
            if match:
                numbers.append(int(match.group(1)))
        n = max(numbers) + 1 if numbers else 1
        return f"v{n}"


def active_knowledge_dir() -> Path:
    """Directory containing live JSON consumed at runtime."""
    if ACTIVE_DIR.is_dir() and any(ACTIVE_DIR.glob("*.json")):
        return ACTIVE_DIR
    return KNOWLEDGE_DIR


def ensure_versioned_layout() -> KnowledgeManifest:
    """
    Migrate flat knowledge/*.json to active/ + versions/v1/ when needed.

    Idempotent if layout already exists.
    """
    manifest = KnowledgeManifest.load()
    ensure_graph_and_reasoning_files()
    if ACTIVE_DIR.is_dir() and any(ACTIVE_DIR.glob("*.json")):
        if not MANIFEST_PATH.is_file():
            manifest.save()
        return manifest

    ACTIVE_DIR.mkdir(parents=True, exist_ok=True)
    VERSIONS_DIR.mkdir(parents=True, exist_ok=True)
    v1 = VERSIONS_DIR / "v1"
    v1.mkdir(parents=True, exist_ok=True)

    for filename in KNOWLEDGE_FILES:
        src = KNOWLEDGE_DIR / filename
        if not src.is_file():
            continue
        shutil.copy2(src, ACTIVE_DIR / filename)
        shutil.copy2(src, v1 / filename)

    if not manifest.history:
        manifest.active_version = "v1"
        manifest.history = [
            {
                "version": "v1",
                "created_at": datetime.now(timezone.utc).isoformat(),
                "notes": "Auto-migrated from flat knowledge/*.json",
            }
        ]
        manifest.save()
    ensure_graph_and_reasoning_files()
    return manifest


def ensure_graph_and_reasoning_files() -> None:
    """Create knowledge_graph.json and reasoning.json when missing."""
    import json as json_mod

    from src.gearbox_analyst.capabilities.knowledge_compile.knowledge_schemas import (
        seed_knowledge_graph_from_rules,
        seed_reasoning_from_rules,
    )

    ACTIVE_DIR.mkdir(parents=True, exist_ok=True)
    rules_path = ACTIVE_DIR / "hypothesis_rules.json"
    if not rules_path.is_file():
        rules_path = KNOWLEDGE_DIR / "hypothesis_rules.json"
    rules_data = json_mod.loads(rules_path.read_text(encoding="utf-8")) if rules_path.is_file() else {}

    for filename, builder in (
        ("knowledge_graph.json", lambda: seed_knowledge_graph_from_rules(rules_data)),
        ("reasoning.json", lambda: seed_reasoning_from_rules(rules_data)),
    ):
        for directory in (ACTIVE_DIR, KNOWLEDGE_DIR):
            path = directory / filename
            if path.is_file():
                continue
            if not rules_data:
                continue
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json_mod.dumps(builder(), indent=2) + "\n", encoding="utf-8")


def snapshot_active_to_version(version: str, *, notes: str = "") -> Path:
    """Copy knowledge/active/ to knowledge/versions/{version}/."""
    dest = VERSIONS_DIR / version
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    for filename in KNOWLEDGE_FILES:
        src = ACTIVE_DIR / filename
        if src.is_file():
            shutil.copy2(src, dest / filename)
    return dest


def copy_version_to_active(version: str) -> None:
    """Restore knowledge/active/ from a saved version."""
    src = VERSIONS_DIR / version
    if not src.is_dir():
        raise FileNotFoundError(f"Version not found: {version}")
    ACTIVE_DIR.mkdir(parents=True, exist_ok=True)
    for filename in KNOWLEDGE_FILES:
        path = src / filename
        if path.is_file():
            shutil.copy2(path, ACTIVE_DIR / filename)

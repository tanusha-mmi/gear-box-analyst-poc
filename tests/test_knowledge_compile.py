"""Tests for versioned knowledge compile / apply pipeline."""

from __future__ import annotations

from pathlib import Path

import pytest

from src.gearbox_analyst.capabilities.knowledge_compile.apply import (
    apply_proposal_to_dicts,
    load_active_json,
)
from src.gearbox_analyst.capabilities.knowledge_compile.compile import run_compile
from src.gearbox_analyst.capabilities.knowledge_compile.manifest import (
    ACTIVE_DIR,
    KnowledgeManifest,
    ensure_versioned_layout,
)
from src.gearbox_analyst.capabilities.knowledge_compile.proposal import (
    KnowledgeProposal,
    ProposalPatch,
)
from src.gearbox_analyst.capabilities.knowledge_compile.source_lifecycle import (
    file_hash,
    move_to_staged,
    promote_to_integrated,
)


@pytest.fixture(autouse=True)
def _ensure_layout() -> None:
    ensure_versioned_layout()


def test_manifest_loads_active_version() -> None:
    manifest = KnowledgeManifest.load()
    assert manifest.active_version.startswith("v")
    assert (ACTIVE_DIR / "hypothesis_rules.json").is_file()


def test_apply_evidence_weight_merge() -> None:
    base = {"hypothesis_rules.json": load_active_json("hypothesis_rules.json")}
    before = base["hypothesis_rules.json"]["evidence_weights"]["ser_above_threshold"]
    proposal = KnowledgeProposal(
        proposal_id="test",
        created_at="2026-01-01T00:00:00+00:00",
        source_documents=[],
        patches=[
            ProposalPatch(
                file="hypothesis_rules.json",
                operations=[
                    {
                        "op": "merge_dict",
                        "path": "evidence_weights",
                        "value": {"ser_above_threshold": 0.81},
                    }
                ],
            )
        ],
    )
    after = apply_proposal_to_dicts(proposal, base)
    assert after["hypothesis_rules.json"]["evidence_weights"]["ser_above_threshold"] == 0.81
    assert before != 0.81


def test_apply_bibliography_addition() -> None:
    base = {"sources_bibliography.json": load_active_json("sources_bibliography.json")}
    proposal = KnowledgeProposal(
        proposal_id="test-bib",
        created_at="2026-01-01T00:00:00+00:00",
        source_documents=[],
        patches=[
            ProposalPatch(
                file="sources_bibliography.json",
                operations=[
                    {
                        "op": "merge_dict",
                        "path": "sources",
                        "value": {
                            "test_standard": {
                                "title": "Test ISO Standard",
                                "year": 2020,
                                "type": "standard",
                            }
                        },
                    }
                ],
            )
        ],
    )
    after = apply_proposal_to_dicts(proposal, base)
    assert "test_standard" in after["sources_bibliography.json"]["sources"]


def test_compile_dry_run_empty_inbox() -> None:
    proposal = run_compile(dry_run=True)
    assert proposal.proposal_id
    review = Path("knowledge/proposals") / proposal.proposal_id / "REVIEW.md"
    assert review.is_file()


def test_manifest_next_version_increments() -> None:
    manifest = KnowledgeManifest.load()
    nxt = manifest.next_version()
    current_num = int(manifest.active_version.lstrip("v"))
    assert int(nxt.lstrip("v")) >= current_num


def test_source_lifecycle_inbox_to_integrated(tmp_path: Path, monkeypatch) -> None:
    inbox = tmp_path / "inbox"
    staged = tmp_path / "staged"
    integrated = tmp_path / "integrated"
    inbox.mkdir()
    staged.mkdir()
    integrated.mkdir()

    monkeypatch.setattr(
        "src.gearbox_analyst.capabilities.knowledge_compile.source_lifecycle.RESEARCH_INBOX_DIR",
        inbox,
    )
    monkeypatch.setattr(
        "src.gearbox_analyst.capabilities.knowledge_compile.source_lifecycle.RESEARCH_STAGED_DIR",
        staged,
    )
    monkeypatch.setattr(
        "src.gearbox_analyst.capabilities.knowledge_compile.source_lifecycle.RESEARCH_INTEGRATED_DIR",
        integrated,
    )

    source = inbox / "paper.md"
    source.write_text("# Test\n\nFacts.", encoding="utf-8")
    content_hash = file_hash(source)

    staged_path = move_to_staged(source, "proposal-1")
    assert staged_path == staged / "proposal-1" / "paper.md"
    assert not source.exists()

    integrated_path = promote_to_integrated("paper.md", proposal_id="proposal-1")
    assert integrated_path == integrated / "paper.md"
    assert not staged_path.exists()


def test_manifest_migrates_compiled_sources_to_inventory() -> None:
    manifest = KnowledgeManifest.load()
    for name, content_hash in manifest.compiled_sources.items():
        entry = manifest.research_inventory.get(name)
        assert entry is not None
        assert entry["content_hash"] == content_hash
        assert entry["status"] == "integrated"

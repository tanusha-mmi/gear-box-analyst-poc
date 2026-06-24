"""Publish approved proposals — version snapshot, eval gate, inbox promotion."""

from __future__ import annotations

import subprocess
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

from src.gearbox_analyst.capabilities.knowledge_compile.apply import (
    apply_proposal_to_dicts,
    load_active_json,
    write_patched_active,
)
from src.gearbox_analyst.capabilities.knowledge_compile.knowledge_repair import (
    repair_knowledge_consistency,
)
from src.gearbox_analyst.capabilities.knowledge_compile.manifest import (
    ACTIVE_DIR,
    KNOWLEDGE_FILES,
    PROPOSALS_DIR,
    KnowledgeManifest,
    copy_version_to_active,
    snapshot_active_to_version,
)
from src.gearbox_analyst.capabilities.knowledge_compile.proposal import KnowledgeProposal
from src.gearbox_analyst.capabilities.knowledge_compile.source_lifecycle import (
    promote_to_integrated,
)
from src.gearbox_analyst.domain.constants import KNOWLEDGE_DIR, PROJECT_ROOT


@dataclass
class PublishResult:
    success: bool
    new_version: str | None
    messages: list[str]


def _run_validate(knowledge_subdir: Path) -> tuple[bool, str]:
    script = KNOWLEDGE_DIR / "_validate_consistency.py"
    proc = subprocess.run(
        [sys.executable, str(script), str(knowledge_subdir)],
        capture_output=True,
        text=True,
        cwd=str(PROJECT_ROOT),
    )
    output = proc.stdout + proc.stderr
    return proc.returncode == 0, output


def _run_pytest() -> tuple[bool, str]:
    proc = subprocess.run(
        [sys.executable, "-m", "pytest", "tests/", "-q"],
        capture_output=True,
        text=True,
        cwd=str(PROJECT_ROOT),
    )
    return proc.returncode == 0, proc.stdout + proc.stderr


def _run_eval_gate(manifest: KnowledgeManifest) -> tuple[bool, float, str]:
    from src.gearbox_analyst.capabilities.evaluation.harness import run_benchmark_eval

    scorecard = run_benchmark_eval(output_json=None)
    rate = float(scorecard.summary.get("damaged_pass_rate", 0))
    baseline = manifest.last_eval_pass_rate
    ok = rate >= baseline - 0.001
    msg = f"damaged_pass_rate={rate:.0%} (baseline {baseline:.0%})"
    return ok, rate, msg


def _promote_sources_to_integrated(
    proposal: KnowledgeProposal,
    *,
    knowledge_version: str,
    manifest: KnowledgeManifest,
) -> None:
    for doc in proposal.source_documents:
        name = doc.get("name")
        content_hash = doc.get("content_hash")
        if not name or not content_hash:
            continue
        promote_to_integrated(name, proposal_id=proposal.proposal_id)
        manifest.record_integrated_source(
            name,
            content_hash,
            proposal_id=proposal.proposal_id,
            knowledge_version=knowledge_version,
        )


def _reload_research_index() -> None:
    import src.gearbox_analyst.infrastructure.llm.research_index as ri

    ri._default_index = None  # noqa: SLF001
    from src.gearbox_analyst.infrastructure.llm.research_index import get_research_index

    get_research_index()


def run_publish(
    proposal_id: str,
    *,
    skip_eval: bool = False,
    skip_tests: bool = False,
) -> PublishResult:
    messages: list[str] = []
    manifest = KnowledgeManifest.load()
    proposal_dir = PROPOSALS_DIR / proposal_id
    proposal = KnowledgeProposal.load(proposal_dir)

    if proposal.errors and not proposal.patches:
        return PublishResult(False, None, ["Proposal has errors and no patches"])

    base: dict[str, dict] = {}
    for patch in proposal.patches:
        if patch.file not in base:
            base[patch.file] = load_active_json(patch.file)

    try:
        patched = apply_proposal_to_dicts(proposal, base)
    except (KeyError, ValueError, TypeError) as exc:
        return PublishResult(False, None, [f"Apply failed: {exc}"])

    # Snapshot current active before change
    current_version = manifest.active_version
    snapshot_active_to_version(
        current_version,
        notes=f"Pre-publish snapshot before {proposal_id}",
    )

    # Write only patched files; copy rest from active unchanged
    full_docs: dict[str, dict] = {}
    for filename in KNOWLEDGE_FILES:
        if filename in patched:
            full_docs[filename] = patched[filename]
        else:
            path = ACTIVE_DIR / filename
            if path.is_file():
                import json

                full_docs[filename] = json.loads(path.read_text(encoding="utf-8"))

    repair_notes = repair_knowledge_consistency(full_docs)
    write_patched_active(full_docs)

    valid, validate_out = _run_validate(ACTIVE_DIR)
    if not valid:
        copy_version_to_active(current_version)
        return PublishResult(
            False,
            None,
            ["Validation failed — rolled back active/", validate_out[-2000:]],
        )
    messages.append("Validation passed")
    if repair_notes:
        messages.extend(repair_notes)

    if not skip_tests:
        tests_ok, test_out = _run_pytest()
        if not tests_ok:
            copy_version_to_active(current_version)
            return PublishResult(
                False,
                None,
                ["pytest failed — rolled back active/", test_out[-2000:]],
            )
        messages.append("pytest passed")
    else:
        messages.append("pytest skipped")

    if not skip_eval:
        eval_ok, rate, eval_msg = _run_eval_gate(manifest)
        if not eval_ok:
            copy_version_to_active(current_version)
            return PublishResult(
                False,
                None,
                [f"Eval regression gate failed: {eval_msg} — rolled back"],
            )
        manifest.last_eval_pass_rate = rate
        messages.append(f"Eval gate passed ({eval_msg})")
    else:
        messages.append("Eval gate skipped")

    new_version = manifest.next_version()
    snapshot_active_to_version(new_version, notes=f"Published from proposal {proposal_id}")
    manifest.active_version = new_version
    manifest.history.append(
        {
            "version": new_version,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "notes": f"Published proposal {proposal_id}",
            "proposal_id": proposal_id,
        }
    )
    manifest.save()
    _promote_sources_to_integrated(
        proposal,
        knowledge_version=new_version,
        manifest=manifest,
    )
    manifest.save()
    _reload_research_index()
    messages.append(f"Published knowledge {new_version}")

    return PublishResult(True, new_version, messages)


def run_rollback(version: str, *, skip_eval: bool = False) -> PublishResult:
    messages: list[str] = []
    manifest = KnowledgeManifest.load()

    try:
        snapshot_active_to_version(manifest.active_version, notes="Pre-rollback snapshot")
        copy_version_to_active(version)
    except FileNotFoundError as exc:
        return PublishResult(False, None, [str(exc)])

    valid, validate_out = _run_validate(ACTIVE_DIR)
    if not valid:
        return PublishResult(False, None, ["Validation failed after rollback", validate_out[-1500:]])

    if not skip_eval:
        eval_ok, rate, eval_msg = _run_eval_gate(manifest)
        if not eval_ok:
            return PublishResult(False, None, [f"Eval gate failed on rollback: {eval_msg}"])
        manifest.last_eval_pass_rate = rate

    manifest.active_version = version
    manifest.history.append(
        {
            "version": version,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "notes": f"Rolled back to {version}",
        }
    )
    manifest.save()
    _reload_research_index()
    messages.append(f"Rolled back to {version}")
    return PublishResult(True, version, messages)

"""Run knowledge compile — inbox → proposal + REVIEW.md."""

from __future__ import annotations

import shutil
from datetime import datetime, timezone
from pathlib import Path

from src.gearbox_analyst.capabilities.knowledge_compile.extractor import (
    extract_patches_from_document,
)
from src.gearbox_analyst.capabilities.knowledge_compile.inbox import list_inbox_documents
from src.gearbox_analyst.capabilities.knowledge_compile.manifest import (
    PROPOSALS_DIR,
    KnowledgeManifest,
)
from src.gearbox_analyst.capabilities.knowledge_compile.proposal import (
    KnowledgeProposal,
    new_proposal_id,
)
from src.gearbox_analyst.capabilities.knowledge_compile.review import write_review
from src.gearbox_analyst.capabilities.knowledge_compile.source_lifecycle import (
    move_to_staged,
)


def _is_auth_llm_error(exc: BaseException) -> bool:
    """True when further LLM calls will fail until credentials are fixed."""
    try:
        from openai import APIStatusError, AuthenticationError

        if isinstance(exc, AuthenticationError):
            return True
        if isinstance(exc, APIStatusError) and exc.status_code in (401, 402):
            return True
    except ImportError:
        pass

    message = str(exc).lower()
    return any(
        token in message
        for token in (
            "insufficient_quota",
            "exceeded your current quota",
            "invalid_api_key",
            "incorrect api key",
        )
    )


def run_compile(*, dry_run: bool = False, limit: int | None = None) -> KnowledgeProposal:
    manifest = KnowledgeManifest.load()
    inbox_docs = list_inbox_documents(manifest)

    proposal_id = new_proposal_id()
    proposal = KnowledgeProposal(
        proposal_id=proposal_id,
        created_at=datetime.now(timezone.utc).isoformat(),
        source_documents=[],
    )

    if not inbox_docs:
        proposal.errors.append(
            "No unprocessed .md or .pdf documents in docs/research/inbox/"
        )
        proposal_dir = PROPOSALS_DIR / proposal_id
        proposal.save(proposal_dir)
        write_review(proposal, proposal_dir)
        manifest.last_compile_id = proposal_id
        manifest.save()
        return proposal

    if dry_run:
        for doc in inbox_docs:
            proposal.source_documents.append(
                {"name": doc.name, "content_hash": doc.content_hash, "dry_run": True}
            )
        proposal.errors.append("Dry run — no LLM extraction performed")
        proposal_dir = PROPOSALS_DIR / proposal_id
        proposal.save(proposal_dir)
        write_review(proposal, proposal_dir)
        manifest.last_compile_id = proposal_id
        manifest.save()
        return proposal

    if limit is not None and limit > 0:
        inbox_docs = inbox_docs[:limit]

    proposal_dir = PROPOSALS_DIR / proposal_id
    sources_dir = proposal_dir / "sources"
    sources_dir.mkdir(parents=True, exist_ok=True)

    total = len(inbox_docs)
    for index, doc in enumerate(inbox_docs, start=1):
        proposal.source_documents.append(
            {"name": doc.name, "content_hash": doc.content_hash}
        )
        shutil.copy2(doc.path, sources_dir / doc.name)
        try:
            patches = extract_patches_from_document(doc.path)
            proposal.patches.extend(patches)
            move_to_staged(doc.path, proposal_id)
            manifest.record_staged_source(doc.name, doc.content_hash, proposal_id)
            proposal.source_documents[-1]["staged"] = True
        except Exception as exc:
            proposal.errors.append(f"{doc.name} ({index}/{total}): {exc}")
            if _is_auth_llm_error(exc):
                proposal.errors.append(
                    "Stopped compile: LLM authentication or billing issue. "
                    "Fix API credentials, then re-run compile."
                )
                break

    proposal.save(proposal_dir)
    write_review(proposal, proposal_dir)
    manifest.last_compile_id = proposal_id
    manifest.save()
    return proposal

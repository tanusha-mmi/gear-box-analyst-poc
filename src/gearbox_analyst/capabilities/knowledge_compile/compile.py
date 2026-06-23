"""Run knowledge compile — inbox → proposal + REVIEW.md."""

from __future__ import annotations

import shutil
from datetime import datetime, timezone
from pathlib import Path

from src.gearbox_analyst.capabilities.knowledge_compile.extractor import (
    extract_patches_from_document,
    load_inbox_document_text,
)
from src.gearbox_analyst.capabilities.knowledge_compile.graph_bootstrap import (
    bootstrap_knowledge_from_document,
    should_bootstrap_graph,
)
from src.gearbox_analyst.capabilities.knowledge_compile.inbox import list_inbox_documents
from src.gearbox_analyst.capabilities.knowledge_compile.manifest import (
    PROPOSALS_DIR,
    KnowledgeManifest,
)
from src.gearbox_analyst.capabilities.knowledge_compile.progress import (
    compile_step,
    log_compile,
    log_compile_banner,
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


def run_compile(
    *,
    dry_run: bool = False,
    limit: int | None = None,
    bootstrap_graph: bool = False,
    full_document: bool = False,
) -> KnowledgeProposal:
    manifest = KnowledgeManifest.load()
    inbox_docs = list_inbox_documents(manifest)

    proposal_id = new_proposal_id()
    proposal = KnowledgeProposal(
        proposal_id=proposal_id,
        created_at=datetime.now(timezone.utc).isoformat(),
        source_documents=[],
    )

    log_compile_banner(
        inbox_count=len(inbox_docs),
        bootstrap_graph=bootstrap_graph,
        dry_run=dry_run,
        limit=limit,
    )
    if full_document:
        log_compile("  Mode:      full-document (all pages; chunked LLM passes, no truncation)")
    if inbox_docs:
        from src.gearbox_analyst.capabilities.knowledge_compile.source_lifecycle import (
            list_inbox_files,
        )

        all_on_disk = len(list_inbox_files())
        skipped = all_on_disk - len(inbox_docs)
        if skipped:
            log_compile(
                f"  Skipping {skipped} inbox file(s) already integrated "
                f"(same hash in manifest; {all_on_disk} on disk, {len(inbox_docs)} pending)"
            )
        if not full_document:
            log_compile(
                "  Each PDF: up to 60 pages / ~80k chars sent to LLM (not the full file if larger)"
            )
        if full_document:
            log_compile(
                "  Full-document: every page extracted; text split into ~70k-char chunks per LLM call"
            )
        log_compile("")

    if not inbox_docs:
        proposal.errors.append(
            "No unprocessed .md or .pdf documents in docs/research/inbox/"
        )
        log_compile("No inbox documents to compile.")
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
    graph_bootstrapped = False
    for index, doc in enumerate(inbox_docs, start=1):
        log_compile(f"[{index}/{total}] {doc.name} ({doc.file_type})")
        proposal.source_documents.append(
            {"name": doc.name, "content_hash": doc.content_hash}
        )
        shutil.copy2(doc.path, sources_dir / doc.name)
        try:
            with compile_step(f"extract text from {doc.name}"):
                body_text, _ = load_inbox_document_text(
                    doc.path,
                    full_document=full_document,
                )
            log_compile(f"  document text: {len(body_text):,} chars")

            use_bootstrap = (bootstrap_graph or should_bootstrap_graph()) and not graph_bootstrapped
            if use_bootstrap:
                log_compile("  using LLM bootstrap (graph + reasoning) — may take several minutes")
                with compile_step(f"LLM bootstrap for {doc.name}"):
                    patches = bootstrap_knowledge_from_document(
                        doc.path,
                        body_text,
                        replace_graph=bootstrap_graph,
                        full_document=full_document,
                    )
                graph_bootstrapped = True
            else:
                log_compile("  using LLM patch extraction")
                with compile_step(f"LLM extract patches for {doc.name}"):
                    patches = extract_patches_from_document(
                        doc.path,
                        full_document=full_document,
                    )
            log_compile(f"  patches from this file: {len(patches)}")
            proposal.patches.extend(patches)
            with compile_step(f"stage {doc.name}"):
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

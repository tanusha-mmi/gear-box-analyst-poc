"""Knowledge versioning CLI — compile, publish, rollback, status."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from src.gearbox_analyst.capabilities.knowledge_compile.compile import run_compile
from src.gearbox_analyst.capabilities.knowledge_compile.inbox import list_inbox_documents
from src.gearbox_analyst.capabilities.knowledge_compile.manifest import (
    PROPOSALS_DIR,
    KnowledgeManifest,
    ensure_versioned_layout,
)
from src.gearbox_analyst.capabilities.knowledge_compile.publish import run_publish, run_rollback
from src.gearbox_analyst.capabilities.knowledge_compile.golden_kit import (
    export_golden_kit,
    restore_golden_kit,
    verify_golden_prerequisites,
)
from src.gearbox_analyst.capabilities.knowledge_compile.reset_for_compile import (
    reset_knowledge_for_compile,
)
from src.gearbox_analyst.capabilities.knowledge_compile.source_lifecycle import (
    ensure_research_dirs,
    list_inbox_files,
    records_from_inventory,
)
from src.gearbox_analyst.domain.constants import (
    RESEARCH_INBOX_DIR,
    RESEARCH_INTEGRATED_DIR,
    RESEARCH_STAGED_DIR,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Versioned knowledge compile and publish")
    sub = parser.add_subparsers(dest="knowledge_cmd", required=True)

    sub.add_parser("status", help="Show active version, inbox, and proposals")
    sub.add_parser("migrate", help="Ensure knowledge/active/ + versions/v1/ layout")

    compile_p = sub.add_parser(
        "compile",
        help="Extract proposals from docs/research/inbox/ — rules, graph, reasoning, and asset knowledge (does not change active/)",
    )
    compile_p.add_argument(
        "--dry-run",
        action="store_true",
        help="List inbox files without LLM extraction",
    )
    compile_p.add_argument(
        "--bootstrap-graph",
        action="store_true",
        help="LLM-generate knowledge_graph.json + reasoning.json from inbox (from scratch if empty)",
    )
    compile_p.add_argument(
        "--limit",
        type=int,
        default=None,
        metavar="N",
        help="Process only the first N inbox files (default: all pending files)",
    )

    compile_p.add_argument(
        "--full-document",
        action="store_true",
        help="Extract all PDF pages and compile via chunked LLM passes (no truncation)",
    )

    reset_p = sub.add_parser(
        "reset-for-compile",
        help="Backup knowledge + reset all compile-target JSON (14 files; baselines preserved)",
    )
    reset_p.add_argument(
        "--dry-run",
        action="store_true",
        help="Show what would be reset without changing files",
    )
    reset_p.add_argument(
        "--yes",
        action="store_true",
        help="Confirm reset (required unless --dry-run)",
    )

    publish_p = sub.add_parser(
        "publish",
        help="Apply a reviewed proposal → new knowledge version",
    )
    publish_p.add_argument(
        "--proposal",
        required=True,
        help="Proposal id (folder name under knowledge/proposals/)",
    )
    publish_p.add_argument(
        "--skip-eval",
        action="store_true",
        help="Skip benchmark eval regression gate (dev only)",
    )
    publish_p.add_argument(
        "--skip-tests",
        action="store_true",
        help="Skip pytest gate (dev only; use when knowledge is still incomplete)",
    )

    rollback_p = sub.add_parser("rollback", help="Restore active/ from a saved version")
    rollback_p.add_argument("--version", required=True, help="e.g. v1")
    rollback_p.add_argument("--skip-eval", action="store_true")

    golden_p = sub.add_parser(
        "golden",
        help="Frozen golden kits — export, verify, or restore exact knowledge snapshots",
    )
    golden_sub = golden_p.add_subparsers(dest="golden_cmd", required=True)

    golden_export = golden_sub.add_parser("export", help="Freeze knowledge/versions/v5 into golden_knowledge/v5/")
    golden_export.add_argument("--version", default="v5", help="Knowledge version to freeze (default: v5)")

    golden_verify = golden_sub.add_parser(
        "verify",
        help="Verify PDFs, data, sensor assets, and golden checksums before restore",
    )
    golden_verify.add_argument("--version", default="v5")

    golden_restore = golden_sub.add_parser(
        "restore",
        help="Rebuild knowledge/ from golden_knowledge/v5/ (backs up existing knowledge/ first)",
    )
    golden_restore.add_argument("--version", default="v5")
    golden_restore.add_argument("--skip-eval", action="store_true", help="Skip D1–D10 eval gate after restore")
    golden_restore.add_argument(
        "--yes",
        action="store_true",
        help="Confirm restore (required unless --verify-only)",
    )
    golden_restore.add_argument(
        "--verify-only",
        action="store_true",
        help="Only run prerequisite checks; do not modify knowledge/",
    )

    return parser


def cmd_status() -> int:
    from src.gearbox_analyst.infrastructure.llm.config import resolve_llm_config

    manifest = ensure_versioned_layout()
    ensure_research_dirs()
    inbox = list_inbox_documents(manifest)
    all_inbox_paths = list_inbox_files()
    skipped_integrated = len(all_inbox_paths) - len(inbox)
    records = records_from_inventory(manifest.research_inventory)
    staged = [record for record in records if record.status == "staged"]
    integrated = [record for record in records if record.status == "integrated"]
    proposals = sorted(PROPOSALS_DIR.glob("*")) if PROPOSALS_DIR.is_dir() else []
    llm = resolve_llm_config()

    print("Knowledge status")
    print(
        f"  LLM provider:       {llm.provider} "
        f"({'configured' if llm.available else 'missing API key'})"
    )
    if llm.available:
        print(f"  LLM model:          {llm.model}")
    print(f"  Active version:     {manifest.active_version}")
    print(f"  Last eval pass:     {manifest.last_eval_pass_rate:.0%}")
    print(f"  Last compile id:    {manifest.last_compile_id or '(none)'}")
    print()
    print("Research sources")
    print(
        f"  Inbox on disk:      {len(all_inbox_paths)} .pdf/.md file(s) in {RESEARCH_INBOX_DIR}"
    )
    if skipped_integrated:
        print(
            f"  Already integrated: {skipped_integrated} skipped (same file hash in manifest — "
            "still in inbox folder but not re-compiled)"
        )
    print(f"  Inbox (pending):    {len(inbox)} file(s) to compile")
    for doc in inbox:
        print(f"    - {doc.name} ({doc.file_type})")
    print(f"  Staged (compiled):  {len(staged)} file(s) in {RESEARCH_STAGED_DIR}")
    for record in staged:
        proposal = record.proposal_id or "(unknown)"
        print(f"    - {record.name} -> proposal {proposal}")
    integrated_names = {record.name for record in integrated}
    manifest_integrated = [
        (name, entry)
        for name, entry in manifest.research_inventory.items()
        if entry.get("status") == "integrated" and name not in integrated_names
    ]
    integrated_total = len(integrated) + len(manifest_integrated)
    print(f"  Integrated:         {integrated_total} source(s) in {RESEARCH_INTEGRATED_DIR}")
    for record in integrated:
        version = record.knowledge_version or manifest.active_version
        print(f"    - {record.name} (knowledge {version})")
    for name, entry in manifest_integrated:
        version = entry.get("knowledge_version") or manifest.active_version
        print(f"    - {name} (knowledge {version}, file not on disk)")
    print()
    print(f"  Saved versions:     {len(manifest.history)}")
    for entry in manifest.history[-5:]:
        print(f"    - {entry.get('version')}: {entry.get('notes', '')[:60]}")
    print(f"  Open proposals:     {len(proposals)}")
    for p in proposals[-5:]:
        print(f"    - {p.name}")
    return 0


def cmd_migrate() -> int:
    manifest = ensure_versioned_layout()
    print(f"Migrated / verified layout. Active version: {manifest.active_version}")
    return 0


def cmd_compile(args: argparse.Namespace) -> int:
    if args.limit is not None and args.limit > 0 and not args.dry_run:
        print(
            f"Note: processing only the first {args.limit} inbox file(s). "
            "Omit --limit to compile all pending files."
        )
    proposal = run_compile(
        dry_run=args.dry_run,
        limit=args.limit,
        bootstrap_graph=args.bootstrap_graph,
        full_document=args.full_document,
    )
    staged_count = sum(1 for doc in proposal.source_documents if doc.get("staged"))
    print(f"Compile complete: proposal {proposal.proposal_id}")
    print(f"  Sources:  {len(proposal.source_documents)}")
    print(f"  Staged:   {staged_count} moved to docs/research/staged/")
    print(f"  Patches:  {len(proposal.patches)}")
    print(f"  Errors:   {len(proposal.errors)}")
    for err in proposal.errors:
        print(f"    - {err}")
    print(f"  Review:   knowledge/proposals/{proposal.proposal_id}/REVIEW.md")

    auth_issue = any("authentication or billing" in err for err in proposal.errors)
    if auth_issue:
        print()
        print("LLM auth/billing issue — compile saved partial progress if any.")
        print("Check OLLAMA_API_KEY / provider limits, then re-run compile.")
        return 1
    return 0 if proposal.patches or args.dry_run else 1


def cmd_reset_for_compile(args: argparse.Namespace) -> int:
    if not args.dry_run and not args.yes:
        print("Refusing to reset without --yes (or use --dry-run to preview).")
        print("This backs up knowledge/ to knowledge/_backup/ then clears compiled JSON.")
        return 1
    result = reset_knowledge_for_compile(dry_run=args.dry_run)
    for msg in result.messages:
        print(msg)
    if args.dry_run:
        print(f"\nDry run only. Re-run with --yes to apply.")
        return 0
    print(f"\nReady for from-scratch compile:")
    print(f"  py -m src.gearbox_analyst knowledge compile --bootstrap-graph --full-document")
    return 0


def cmd_publish(args: argparse.Namespace) -> int:
    result = run_publish(args.proposal, skip_eval=args.skip_eval, skip_tests=args.skip_tests)
    for msg in result.messages:
        print(msg)
    if result.success:
        print(f"Active knowledge: {result.new_version}")
        return 0
    return 1


def cmd_rollback(args: argparse.Namespace) -> int:
    result = run_rollback(args.version, skip_eval=args.skip_eval)
    for msg in result.messages:
        print(msg)
    return 0 if result.success else 1


def cmd_golden_export(args: argparse.Namespace) -> int:
    result = export_golden_kit(version=args.version)
    for msg in result.messages:
        print(msg)
    return 0 if result.success else 1


def cmd_golden_verify(args: argparse.Namespace) -> int:
    result = verify_golden_prerequisites(version=args.version)
    for msg in result.messages:
        print(msg)
    for warning in result.warnings:
        print(f"Warning: {warning}")
    if result.errors:
        print("Errors:")
        for err in result.errors:
            print(f"  - {err}")
    return 0 if result.ok else 1


def cmd_golden_restore(args: argparse.Namespace) -> int:
    if args.verify_only:
        return cmd_golden_verify(args)
    if not args.yes:
        print("Refusing to restore without --yes (or use --verify-only to check inputs only).")
        print("This backs up knowledge/ then replaces it from golden_knowledge/v5/.")
        return 1
    result = restore_golden_kit(version=args.version, skip_eval=args.skip_eval)
    for msg in result.messages:
        print(msg)
    return 0 if result.success else 1


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.knowledge_cmd == "status":
        return cmd_status()
    if args.knowledge_cmd == "migrate":
        return cmd_migrate()
    if args.knowledge_cmd == "compile":
        return cmd_compile(args)
    if args.knowledge_cmd == "reset-for-compile":
        return cmd_reset_for_compile(args)
    if args.knowledge_cmd == "publish":
        return cmd_publish(args)
    if args.knowledge_cmd == "rollback":
        return cmd_rollback(args)
    if args.knowledge_cmd == "golden":
        if args.golden_cmd == "export":
            return cmd_golden_export(args)
        if args.golden_cmd == "verify":
            return cmd_golden_verify(args)
        if args.golden_cmd == "restore":
            return cmd_golden_restore(args)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

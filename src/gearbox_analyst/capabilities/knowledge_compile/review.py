"""Human-readable REVIEW.md for knowledge proposals."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from src.gearbox_analyst.capabilities.knowledge_compile.apply import (
    apply_proposal_to_dicts,
    load_active_json,
)
from src.gearbox_analyst.capabilities.knowledge_compile.manifest import PATCHABLE_FILES
from src.gearbox_analyst.capabilities.knowledge_compile.proposal import KnowledgeProposal


def _diff_section(before: Any, after: Any, label: str) -> list[str]:
    lines: list[str] = []
    if before == after:
        return lines
    lines.append(f"### {label}")
    lines.append("")
    lines.append("**Before:**")
    lines.append("```json")
    lines.append(json.dumps(before, indent=2)[:4000])
    lines.append("```")
    lines.append("")
    lines.append("**After (proposed):**")
    lines.append("```json")
    lines.append(json.dumps(after, indent=2)[:4000])
    lines.append("```")
    lines.append("")
    return lines


def render_review(proposal: KnowledgeProposal) -> str:
    lines: list[str] = [
        "# Knowledge compile proposal — review",
        "",
        f"**Proposal ID:** `{proposal.proposal_id}`",
        f"**Created:** {proposal.created_at}",
        "",
        "## Source documents",
        "",
    ]
    for doc in proposal.source_documents:
        lines.append(f"- `{doc.get('name')}` (hash `{doc.get('content_hash', '')[:8]}…`)")
    lines.append("")

    if proposal.errors:
        lines.append("## Errors")
        lines.append("")
        for err in proposal.errors:
            lines.append(f"- {err}")
        lines.append("")

    if not proposal.patches:
        lines.append("_No patches proposed. Add engineering facts to the inbox markdown._")
        lines.append("")
        return "\n".join(lines)

    base: dict[str, dict[str, Any]] = {}
    for filename in PATCHABLE_FILES:
        path_file = proposal.patches[0]  # lazy — load all patchable that exist
        _ = path_file
    for patch in proposal.patches:
        if patch.file not in base:
            try:
                base[patch.file] = load_active_json(patch.file)
            except FileNotFoundError:
                base[patch.file] = {}

    try:
        after = apply_proposal_to_dicts(proposal, base)
    except (KeyError, ValueError, TypeError) as exc:
        lines.append(f"## Apply preview failed: {exc}")
        return "\n".join(lines)

    lines.append("## Proposed changes")
    lines.append("")

    for patch in proposal.patches:
        lines.append(f"## File: `{patch.file}`")
        lines.append("")
        if patch.rationale:
            lines.append(f"_{patch.rationale}_")
            lines.append("")
        before_doc = base.get(patch.file, {})
        after_doc = after.get(patch.file, {})
        for op in patch.operations:
            path = op.get("path", "")
            if op["op"] == "merge_dict":
                before_val = before_doc
                after_val = after_doc
                for part in path.split("."):
                    before_val = before_val.get(part, {}) if isinstance(before_val, dict) else {}
                    after_val = after_val.get(part, {}) if isinstance(after_val, dict) else {}
                lines.extend(
                    _diff_section(
                        before_val,
                        after_val,
                        f"merge `{path}` (+ {list(op.get('value', {}).keys())})",
                    )
                )
            elif op["op"] == "append_list":
                before_list = before_doc
                after_list = after_doc
                for part in path.split("."):
                    before_list = before_list.get(part, []) if isinstance(before_list, dict) else []
                    after_list = after_list.get(part, []) if isinstance(after_list, dict) else []
                new_items = after_list[len(before_list) :] if isinstance(after_list, list) else []
                lines.append(f"### append to `{path}`")
                lines.append("")
                lines.append("```json")
                lines.append(json.dumps(new_items, indent=2))
                lines.append("```")
                lines.append("")

    lines.append("## Publish")
    lines.append("")
    lines.append("```bash")
    lines.append(
        f"py -m src.gearbox_analyst knowledge publish --proposal {proposal.proposal_id}"
    )
    lines.append("```")
    lines.append("")
    return "\n".join(lines)


def write_review(proposal: KnowledgeProposal, proposal_dir: Path) -> Path:
    path = proposal_dir / "REVIEW.md"
    path.write_text(render_review(proposal), encoding="utf-8")
    return path

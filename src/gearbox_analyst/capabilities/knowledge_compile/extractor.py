"""LLM extraction of structured knowledge patches from markdown research."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from src.gearbox_analyst.capabilities.knowledge_compile.manifest import (
    ACTIVE_DIR,
    PATCHABLE_FILES,
)
from src.gearbox_analyst.capabilities.knowledge_compile.pdf_text import extract_pdf_text
from src.gearbox_analyst.capabilities.knowledge_compile.proposal import ProposalPatch
EXTRACTION_SCHEMA = """
Return ONLY valid JSON with this shape (no markdown fences):
{
  "bibliography_additions": {
    "source_id": {
      "title": "string",
      "authors": ["string"],
      "year": 2020,
      "type": "standard|report|study|journal|internal",
      "url": "optional",
      "notes": "optional"
    }
  },
  "evidence_weight_changes": {
    "weight_key": new_float_value
  },
  "hypothesis_rule_additions": [
    {
      "id": "rule_unique_id",
      "failure_mode": "string or [strings]",
      "component": "string",
      "source_ids": ["source_id"],
      "confidence_if_matched": "low|medium|high",
      "evidence_pattern": { "sensors": [], "analyses": [], "conditions": [] },
      "note": "optional"
    }
  ],
  "failure_mode_additions": {
    "failure_mode_id": {
      "name": "Display Name",
      "description": "string",
      "symptoms": ["string"],
      "recommended_actions": ["string"]
    }
  },
  "disambiguation_additions": {
    "matrix_key": {
      "favor_a": ["indicator"],
      "favor_b": ["indicator"]
    }
  },
  "rationale": "one paragraph citing the source document"
}
Only include keys with real changes. Do not invent sensor IDs outside AN3-AN10.
"""


def _load_active_excerpts() -> dict[str, Any]:
    excerpts: dict[str, Any] = {}
    for filename in PATCHABLE_FILES:
        path = ACTIVE_DIR / filename
        if path.is_file():
            excerpts[filename] = json.loads(path.read_text(encoding="utf-8"))
    return excerpts


def _load_compact_excerpts() -> dict[str, Any]:
    """Smaller knowledge snapshot for LLM compile (fits Groq token limits)."""
    full = _load_active_excerpts()
    compact: dict[str, Any] = {}

    hr = full.get("hypothesis_rules.json", {})
    compact["hypothesis_rules.json"] = {
        "evidence_weights": hr.get("evidence_weights"),
        "stage_sensor_agreement": hr.get("stage_sensor_agreement"),
        "existing_rules": [
            {
                "id": rule.get("id"),
                "failure_mode": rule.get("failure_mode"),
                "component": rule.get("component"),
            }
            for rule in hr.get("hypothesis_rules", [])
        ],
        "disambiguation_matrix": hr.get("disambiguation_matrix"),
    }

    gf = full.get("gear_failures.json", {})
    compact["gear_failures.json"] = {
        "failure_mode_aliases": gf.get("failure_mode_aliases"),
        "failure_modes": {
            fid: {"name": fm.get("name"), "category": fm.get("category")}
            for fid, fm in (gf.get("failure_modes") or {}).items()
        },
    }

    bib = full.get("sources_bibliography.json", {})
    compact["sources_bibliography.json"] = {
        "sources": {
            sid: {"title": src.get("title"), "year": src.get("year"), "type": src.get("type")}
            for sid, src in (bib.get("sources") or {}).items()
        }
    }

    atc = full.get("analysis_tool_catalog.json", {})
    compact["analysis_tool_catalog.json"] = {
        "deep_dive_triggers": atc.get("deep_dive_triggers"),
        "screening_sequence": atc.get("screening_sequence"),
    }

    fr = full.get("frequency_reference.json", {})
    compact["frequency_reference.json"] = {
        "envelope_bands_hz": fr.get("envelope_bands_hz"),
        "note": "GMF/bearing tables omitted — add frequency patches only when source cites values",
    }

    return compact


def _truncate_document_text(text: str, max_chars: int) -> str:
    if len(text) <= max_chars:
        return text
    return text[:max_chars] + "\n\n[... document truncated for LLM context limit ...]"


def _build_compile_user_message(
    doc_path: Path,
    body_text: str,
    format_label: str,
    excerpts: dict[str, Any],
    *,
    max_doc_chars: int,
    max_prompt_chars: int,
) -> str:
    document_text = _truncate_document_text(body_text, max_doc_chars)
    payload: dict[str, Any] = {
        "source_document": doc_path.name,
        "format": format_label,
        "document_text": document_text,
        "current_knowledge_excerpts": excerpts,
    }
    user = json.dumps(payload, separators=(",", ":"))
    while len(user) > max_prompt_chars and len(payload["document_text"]) > 1500:
        new_len = int(len(payload["document_text"]) * 0.7)
        payload["document_text"] = _truncate_document_text(
            payload["document_text"],
            new_len,
        )
        user = json.dumps(payload, separators=(",", ":"))

    if len(user) > max_prompt_chars:
        raise ValueError(
            f"Compile prompt too large ({len(user)} chars) for {doc_path.name}. "
            "Lower KNOWLEDGE_COMPILE_MAX_DOC_CHARS or use a shorter source document."
        )
    return user


def _build_patches_from_extraction(
    extraction: dict[str, Any],
    *,
    source_doc: str,
) -> list[ProposalPatch]:
    patches: list[ProposalPatch] = []
    rationale = extraction.get("rationale", f"Derived from {source_doc}")

    bib = extraction.get("bibliography_additions") or {}
    if bib:
        ops = [
            {"op": "merge_dict", "path": "sources", "value": bib}
            for _ in [None]
        ]
        patches.append(
            ProposalPatch(
                file="sources_bibliography.json",
                operations=ops,
                rationale=rationale,
            )
        )

    weights = extraction.get("evidence_weight_changes") or {}
    if weights:
        ops = [
            {"op": "merge_dict", "path": "evidence_weights", "value": weights}
        ]
        patches.append(
            ProposalPatch(
                file="hypothesis_rules.json",
                operations=ops,
                rationale=rationale,
            )
        )

    rules = extraction.get("hypothesis_rule_additions") or []
    if rules:
        ops = [
            {"op": "append_list", "path": "hypothesis_rules", "value": rules}
        ]
        patches.append(
            ProposalPatch(
                file="hypothesis_rules.json",
                operations=ops,
                rationale=rationale,
            )
        )

    disambig = extraction.get("disambiguation_additions") or {}
    if disambig:
        ops = [
            {"op": "merge_dict", "path": "disambiguation_matrix", "value": disambig}
        ]
        patches.append(
            ProposalPatch(
                file="hypothesis_rules.json",
                operations=ops,
                rationale=rationale,
            )
        )

    failures = extraction.get("failure_mode_additions") or {}
    if failures:
        ops = [
            {"op": "merge_dict", "path": "failure_modes", "value": failures}
        ]
        patches.append(
            ProposalPatch(
                file="gear_failures.json",
                operations=ops,
                rationale=rationale,
            )
        )

    return patches


def load_inbox_document_text(
    path: Path,
    *,
    max_chars: int | None = None,
    max_pdf_pages: int | None = None,
) -> tuple[str, str]:
    """Return (body_text, format_label) for an inbox .md or .pdf file."""
    from src.gearbox_analyst.capabilities.knowledge_compile.pdf_text import (
        GROQ_MAX_PDF_CHARS,
        GROQ_MAX_PDF_PAGES,
        MAX_PDF_CHARS,
        MAX_PDF_PAGES,
    )
    from src.gearbox_analyst.infrastructure.llm.config import resolve_llm_config

    suffix = path.suffix.lower()
    if suffix == ".md":
        text = path.read_text(encoding="utf-8")
        if max_chars is not None:
            text = _truncate_document_text(text, max_chars)
        return text, "markdown"

    if suffix == ".pdf":
        if max_chars is None or max_pdf_pages is None:
            cfg = resolve_llm_config()
            if cfg.provider == "groq":
                max_chars = max_chars or GROQ_MAX_PDF_CHARS
                max_pdf_pages = max_pdf_pages or GROQ_MAX_PDF_PAGES
            else:
                max_chars = max_chars or MAX_PDF_CHARS
                max_pdf_pages = max_pdf_pages or MAX_PDF_PAGES
        return (
            extract_pdf_text(path, max_pages=max_pdf_pages, max_chars=max_chars),
            "pdf_text",
        )

    raise ValueError(f"Unsupported inbox document type: {path.name}")


def extract_patches_from_document(
    doc_path: Path,
    *,
    client: object | None = None,
    dry_run: bool = False,
) -> list[ProposalPatch]:
    """Run LLM extraction on one inbox markdown or PDF file."""
    if dry_run:
        return []

    if client is None:
        from src.gearbox_analyst.infrastructure.llm.client import LLMClient

        client = LLMClient()
    if not client.available:
        from src.gearbox_analyst.infrastructure.llm.config import missing_llm_key_message

        raise RuntimeError(missing_llm_key_message())

    from src.gearbox_analyst.infrastructure.llm.config import compile_context_limits

    max_doc_chars, max_prompt_chars = compile_context_limits()
    body_text, format_label = load_inbox_document_text(
        doc_path,
        max_chars=max_doc_chars,
    )
    excerpts = _load_compact_excerpts()
    system = (
        "You are an engineering knowledge curator for wind-turbine gearbox vibration analysis. "
        "Extract ONLY factual updates supported by the source document. "
        "Output must match the JSON schema exactly."
        + EXTRACTION_SCHEMA
    )
    user = _build_compile_user_message(
        doc_path,
        body_text,
        format_label,
        excerpts,
        max_doc_chars=max_doc_chars,
        max_prompt_chars=max_prompt_chars,
    )
    raw = client.complete(system, user, temperature=0.1)
    if not raw:
        raise RuntimeError(f"LLM returned no extraction for {doc_path.name}")

    text = raw.strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[-1].rsplit("```", 1)[0].strip()

    extraction = json.loads(text)
    return _build_patches_from_extraction(extraction, source_doc=doc_path.name)


def extract_patches_from_markdown(
    md_path: Path,
    *,
    client: object | None = None,
    dry_run: bool = False,
) -> list[ProposalPatch]:
    """Backward-compatible alias for markdown-only extraction."""
    return extract_patches_from_document(
        md_path, client=client, dry_run=dry_run
    )

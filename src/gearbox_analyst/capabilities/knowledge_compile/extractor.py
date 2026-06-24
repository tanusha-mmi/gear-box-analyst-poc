"""LLM extraction of structured knowledge patches from markdown research."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from src.gearbox_analyst.capabilities.knowledge_compile.manifest import (
    ACTIVE_DIR,
    PATCHABLE_FILES,
)
from src.gearbox_analyst.capabilities.knowledge_compile.asset_schemas import (
    ASSET_EXTRACTION_SCHEMA,
    patches_from_asset_extractions,
)
from src.gearbox_analyst.capabilities.knowledge_compile.extraction_contract import (
    CANONICAL_FORMAT_RULES,
    format_retry_feedback,
    normalize_extraction,
    validate_extraction,
)
from src.gearbox_analyst.capabilities.knowledge_compile.pdf_text import extract_pdf_text
from src.gearbox_analyst.capabilities.knowledge_compile.proposal import ProposalPatch

MAX_EXTRACTION_ATTEMPTS = 3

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
  "graph_additions": {
    "nodes": [{"id": "node_id", "type": "sensor|metric|failure_mode|component|source", "label": "string"}],
    "edges": [{"id": "edge_id", "from": "node_id", "to": "node_id", "relation": "indicates|affects|monitors|supports", "rule_id": "optional"}]
  },
  "reasoning_additions": {
    "rule_id": {
      "summary": "conclusion logic paragraph",
      "steps": [{"kind": "observation|condition_check|inference", "text": "string"}],
      "source_citations": [
        {"source_id": "id", "document": "filename", "line_start": 10, "line_end": 14, "excerpt": "quoted text"}
      ]
    }
  },
  "rationale": "one paragraph citing the source document with L{n} line references",
""" + ASSET_EXTRACTION_SCHEMA + """
}
Only include keys with real changes. Do not invent sensor IDs outside AN3-AN10.
Cite source lines using line_start/line_end from document_text L{n}: prefixes.
Extract asset geometry, sensors, bearings, frequencies, and damage history when present in the source.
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
        "tool_ids": list((atc.get("tools") or {}).keys())[:12],
        "screening_sequence": atc.get("screening_sequence"),
    }

    if (ACTIVE_DIR / "knowledge_graph.json").is_file():
        kg = json.loads((ACTIVE_DIR / "knowledge_graph.json").read_text(encoding="utf-8"))
        compact["knowledge_graph.json"] = {
            "node_count": len(kg.get("nodes", [])),
            "edge_count": len(kg.get("edges", [])),
        }

    if (ACTIVE_DIR / "reasoning.json").is_file():
        rs = json.loads((ACTIVE_DIR / "reasoning.json").read_text(encoding="utf-8"))
        chains = rs.get("chains") or {}
        compact["reasoning.json"] = {
            "chain_ids": list(chains.keys())[:30],
            "rules_needing_line_citations": [
                rule_id
                for rule_id, chain in chains.items()
                if isinstance(chain, dict)
                and any(
                    isinstance(c, dict) and c.get("line_start") is None
                    for c in (chain.get("source_citations") or [])
                )
            ][:30],
        }

    cr = full.get("component_registry.json", {})
    compact["component_registry.json"] = {
        "sensor_ids": list((cr.get("sensor_registry") or {}).keys()),
        "stage_ids": list((cr.get("stages") or {}).keys()),
    }
    sl = full.get("sensor_locations.json", {})
    compact["sensor_locations.json"] = {
        "sensor_ids": list((sl.get("sensors") or {}).keys())[:12],
    }
    dh = full.get("gearbox_damage_history.json", {})
    compact["gearbox_damage_history.json"] = {
        "damage_count": len(dh.get("nrel_table_5_damage") or []),
    }
    fr = full.get("frequency_reference.json", {})
    if fr:
        compact["frequency_reference.json"] = {
            "envelope_bands_hz": fr.get("envelope_bands_hz"),
            "gmf_stages": list((fr.get("gear_mesh_frequencies") or {}).keys()),
            "bearing_ids": list((fr.get("bearing_defect_frequencies") or {}).keys())[:15],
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
    extraction = normalize_extraction(extraction)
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

    graph = extraction.get("graph_additions") or {}
    if graph.get("nodes") or graph.get("edges"):
        ops = []
        if graph.get("nodes"):
            ops.append({"op": "append_list", "path": "nodes", "value": graph["nodes"]})
        if graph.get("edges"):
            ops.append({"op": "append_list", "path": "edges", "value": graph["edges"]})
        if ops:
            patches.append(
                ProposalPatch(
                    file="knowledge_graph.json",
                    operations=ops,
                    rationale=rationale,
                )
            )

    reasoning = extraction.get("reasoning_additions") or {}
    if reasoning:
        patches.append(
            ProposalPatch(
                file="reasoning.json",
                operations=[{"op": "merge_dict", "path": "chains", "value": reasoning}],
                rationale=rationale,
            )
        )

    patches.extend(patches_from_asset_extractions(extraction, rationale=rationale))

    return patches


def load_inbox_document_text(
    path: Path,
    *,
    max_chars: int | None = None,
    max_pdf_pages: int | None = None,
    full_document: bool = False,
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
        from src.gearbox_analyst.capabilities.knowledge_compile.line_numbered_text import (
            annotate_lines,
        )

        text = annotate_lines(text)
        if not full_document and max_chars is not None:
            text = _truncate_document_text(text, max_chars)
        return text, "markdown_line_numbered"

    if suffix == ".pdf":
        if full_document:
            pdf_pages = None
            pdf_chars = None
        elif max_chars is None or max_pdf_pages is None:
            cfg = resolve_llm_config()
            if cfg.provider == "groq":
                pdf_chars = max_chars or GROQ_MAX_PDF_CHARS
                pdf_pages = max_pdf_pages or GROQ_MAX_PDF_PAGES
            else:
                pdf_chars = max_chars or MAX_PDF_CHARS
                pdf_pages = max_pdf_pages or MAX_PDF_PAGES
        else:
            pdf_chars = max_chars
            pdf_pages = max_pdf_pages
        return (
            extract_pdf_text(path, max_pages=pdf_pages, max_chars=pdf_chars),
            "pdf_text",
        )

    raise ValueError(f"Unsupported inbox document type: {path.name}")


def _parse_llm_extraction(raw: str) -> dict[str, Any]:
    text = raw.strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[-1].rsplit("```", 1)[0].strip()
    return json.loads(text)


def _extract_patches_from_text(
    doc_path: Path,
    body_text: str,
    format_label: str,
    *,
    client: Any,
    chunk_note: str = "",
) -> list[ProposalPatch]:
    from src.gearbox_analyst.infrastructure.llm.config import compile_context_limits

    max_doc_chars, max_prompt_chars = compile_context_limits()
    excerpts = _load_compact_excerpts()
    system = (
        "You are an engineering knowledge curator for wind-turbine gearbox vibration analysis. "
        "Extract ONLY factual updates supported by the source document. "
        "When current_knowledge_excerpts lists rules_needing_line_citations, emit reasoning_additions "
        "for those rule ids (exact keys from chain_ids) with source_citations using line_start/line_end "
        "from document_text L{n}: prefixes, document filename, and excerpt quotes. "
        "Do not invent new rule ids. "
        "Output must match the JSON schema exactly — use canonical IDs and nested hz_at_1800/hz_at_1200 objects."
        + EXTRACTION_SCHEMA
        + CANONICAL_FORMAT_RULES
    )
    if chunk_note:
        system += f"\n\nDocument section: {chunk_note}"

    user = _build_compile_user_message(
        doc_path,
        body_text,
        format_label,
        excerpts,
        max_doc_chars=max_doc_chars,
        max_prompt_chars=max_prompt_chars,
    )

    extraction: dict[str, Any] | None = None
    last_errors: list[str] = []
    for attempt in range(1, MAX_EXTRACTION_ATTEMPTS + 1):
        attempt_user = user
        if last_errors:
            attempt_user = user + "\n\n" + format_retry_feedback(last_errors)

        raw = client.complete(system, attempt_user, temperature=0.1)
        if not raw:
            raise RuntimeError(f"LLM returned no extraction for {doc_path.name}{chunk_note}")

        candidate = normalize_extraction(_parse_llm_extraction(raw))
        errors = validate_extraction(candidate)
        if not errors:
            extraction = candidate
            break
        last_errors = errors
        from src.gearbox_analyst.capabilities.knowledge_compile.progress import log_compile

        log_compile(
            f"  extraction validation failed (attempt {attempt}/{MAX_EXTRACTION_ATTEMPTS}): "
            f"{errors[0]}"
            + (f" (+{len(errors) - 1} more)" if len(errors) > 1 else "")
        )

    if extraction is None:
        detail = "; ".join(last_errors[:5])
        raise RuntimeError(
            f"Extraction for {doc_path.name}{chunk_note} failed validation after "
            f"{MAX_EXTRACTION_ATTEMPTS} attempts: {detail}"
        )

    return _build_patches_from_extraction(extraction, source_doc=doc_path.name)


def extract_patches_from_document(
    doc_path: Path,
    *,
    client: object | None = None,
    dry_run: bool = False,
    full_document: bool = False,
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

    from src.gearbox_analyst.capabilities.knowledge_compile.document_chunks import (
        chunk_line_numbered_text,
    )
    from src.gearbox_analyst.capabilities.knowledge_compile.progress import log_compile
    from src.gearbox_analyst.infrastructure.llm.config import compile_context_limits

    chunk_chars, _ = compile_context_limits(full_document=full_document)
    body_text, format_label = load_inbox_document_text(
        doc_path,
        full_document=full_document,
        max_chars=None if full_document else chunk_chars,
    )

    chunks = chunk_line_numbered_text(body_text, chunk_chars)
    if len(chunks) > 1:
        log_compile(
            f"  full document: {len(body_text):,} chars -> {len(chunks)} LLM chunk(s)"
        )

    all_patches: list[ProposalPatch] = []
    for chunk in chunks:
        note = ""
        if chunk.total > 1:
            note = (
                f" (chunk {chunk.index}/{chunk.total}, "
                f"lines {chunk.line_start}-{chunk.line_end})"
            )
            log_compile(f"  chunk {chunk.index}/{chunk.total}: lines {chunk.line_start}-{chunk.line_end}")
        all_patches.extend(
            _extract_patches_from_text(
                doc_path,
                chunk.text,
                format_label,
                client=client,
                chunk_note=note,
            )
        )
    return all_patches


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

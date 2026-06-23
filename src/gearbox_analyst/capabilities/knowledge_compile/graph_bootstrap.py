"""LLM bootstrap of knowledge_graph.json and reasoning.json from source documents."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from src.gearbox_analyst.capabilities.knowledge_compile.asset_schemas import (
    ASSET_EXTRACTION_SCHEMA,
    patches_from_asset_extractions,
)
from src.gearbox_analyst.capabilities.knowledge_compile.knowledge_schemas import (
    empty_knowledge_graph,
    knowledge_graph_is_empty,
)
from src.gearbox_analyst.capabilities.knowledge_compile.line_numbered_text import (
    annotate_lines,
)
from src.gearbox_analyst.capabilities.knowledge_compile.proposal import ProposalPatch

GRAPH_BOOTSTRAP_SCHEMA = """
Return ONLY valid JSON (no markdown fences):
{
  "knowledge_graph": {
    "nodes": [
      {
        "id": "unique_node_id",
        "type": "component|failure_mode|sensor|metric|symptom|source",
        "label": "Human label",
        "component_id": "optional",
        "failure_mode_id": "optional",
        "sensor_id": "optional",
        "metric_key": "optional",
        "source_id": "optional"
      }
    ],
    "edges": [
      {
        "id": "unique_edge_id",
        "from": "node_id",
        "to": "node_id",
        "relation": "indicates|affects|monitors|supports|requires",
        "rule_id": "optional"
      }
    ]
  },
  "reasoning_chains": {
    "rule_unique_id": {
      "summary": "One paragraph conclusion logic",
      "steps": [
        {"kind": "observation|condition_check|inference", "text": "step description"}
      ],
      "source_citations": [
        {
          "source_id": "bibliography_id",
          "document": "source filename",
          "line_start": 42,
          "line_end": 48,
          "excerpt": "quoted supporting text"
        }
      ]
    }
  },
  "bibliography_additions": {},
  "hypothesis_rule_additions": [],
  "rationale": "why this graph was built from the documents"
""" + ASSET_EXTRACTION_SCHEMA + """
}
Use line numbers exactly as shown in document_text (L{n}: prefixes).
Sensor IDs must be AN3–AN10 only. Do not invent physics not supported by sources.
Extract component registry, sensor locations, kinematics, bearings, frequencies, and damage history when cited.
"""


def _parse_llm_json(raw: str) -> dict[str, Any]:
    text = raw.strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[-1].rsplit("```", 1)[0].strip()
    return json.loads(text)


def _reasoning_chain_count() -> int:
    from src.gearbox_analyst.capabilities.knowledge_compile.manifest import ACTIVE_DIR

    path = ACTIVE_DIR / "reasoning.json"
    if not path.is_file():
        return 0
    data = json.loads(path.read_text(encoding="utf-8"))
    return len(data.get("chains", {}))


def _patches_from_bootstrap(extraction: dict[str, Any], *, source_doc: str) -> list[ProposalPatch]:
    patches: list[ProposalPatch] = []
    rationale = extraction.get("rationale", f"Graph bootstrap from {source_doc}")

    graph = extraction.get("knowledge_graph") or {}
    if graph.get("nodes"):
        patches.append(
            ProposalPatch(
                file="knowledge_graph.json",
                operations=[
                    {
                        "op": "set",
                        "path": "provenance",
                        "value": f"LLM bootstrap from {source_doc}",
                    },
                    {"op": "set", "path": "nodes", "value": graph.get("nodes", [])},
                    {"op": "set", "path": "edges", "value": graph.get("edges", [])},
                ],
                rationale=rationale,
            )
        )

    chains = extraction.get("reasoning_chains") or {}
    if chains:
        patches.append(
            ProposalPatch(
                file="reasoning.json",
                operations=[{"op": "merge_dict", "path": "chains", "value": chains}],
                rationale=rationale,
            )
        )

    bib = extraction.get("bibliography_additions") or {}
    if bib:
        patches.append(
            ProposalPatch(
                file="sources_bibliography.json",
                operations=[{"op": "merge_dict", "path": "sources", "value": bib}],
                rationale=rationale,
            )
        )

    rules = extraction.get("hypothesis_rule_additions") or []
    if rules:
        patches.append(
            ProposalPatch(
                file="hypothesis_rules.json",
                operations=[{"op": "append_list", "path": "hypothesis_rules", "value": rules}],
                rationale=rationale,
            )
        )

    patches.extend(patches_from_asset_extractions(extraction, rationale=rationale))

    return patches


def bootstrap_knowledge_from_document(
    doc_path: Path,
    document_text: str,
    *,
    client: Any | None = None,
    replace_graph: bool = False,
    full_document: bool = False,
) -> list[ProposalPatch]:
    """
    LLM-generate knowledge graph + reasoning chains from a single source document.

    When ``replace_graph`` is false and the active graph already has nodes, only
    reasoning/bibliography/rule patches are merged.
    """
    if client is None:
        from src.gearbox_analyst.infrastructure.llm.client import LLMClient

        client = LLMClient()
    if not client.available:
        from src.gearbox_analyst.infrastructure.llm.config import missing_llm_key_message

        raise RuntimeError(missing_llm_key_message())

    from src.gearbox_analyst.capabilities.knowledge_compile.document_chunks import (
        chunk_line_numbered_text,
    )
    from src.gearbox_analyst.capabilities.knowledge_compile.extractor import (
        _build_compile_user_message,
        _extract_patches_from_text,
        _load_compact_excerpts,
        _truncate_document_text,
    )
    from src.gearbox_analyst.capabilities.knowledge_compile.manifest import ACTIVE_DIR
    from src.gearbox_analyst.capabilities.knowledge_compile.progress import log_compile
    from src.gearbox_analyst.infrastructure.llm.config import compile_context_limits

    graph_path = ACTIVE_DIR / "knowledge_graph.json"
    current_graph = empty_knowledge_graph()
    if graph_path.is_file():
        current_graph = json.loads(graph_path.read_text(encoding="utf-8"))

    chunk_chars, max_prompt_chars = compile_context_limits(full_document=full_document)
    numbered_text = (
        annotate_lines(document_text) if not document_text.startswith("L1:") else document_text
    )
    if not full_document:
        numbered_text = _truncate_document_text(numbered_text, chunk_chars)

    chunks = chunk_line_numbered_text(numbered_text, chunk_chars)
    if len(chunks) > 1:
        log_compile(
            f"  full document: {len(numbered_text):,} chars -> {len(chunks)} LLM chunk(s)"
        )

    all_patches: list[ProposalPatch] = []
    for chunk in chunks:
        if chunk.total > 1:
            log_compile(
                f"  chunk {chunk.index}/{chunk.total}: lines {chunk.line_start}-{chunk.line_end}"
            )
        chunk_note = (
            f"chunk {chunk.index}/{chunk.total}, lines {chunk.line_start}-{chunk.line_end}"
            if chunk.total > 1
            else ""
        )
        if chunk.index == 1:
            all_patches.extend(
                _bootstrap_single_chunk(
                    doc_path,
                    chunk.text,
                    client=client,
                    replace_graph=replace_graph,
                    current_graph=current_graph,
                    max_prompt_chars=max_prompt_chars,
                    chunk_chars=chunk_chars,
                    chunk_note=chunk_note,
                )
            )
        else:
            all_patches.extend(
                _extract_patches_from_text(
                    doc_path,
                    chunk.text,
                    "bootstrap_line_numbered",
                    client=client,
                    chunk_note=chunk_note,
                )
            )
    return all_patches


def _bootstrap_single_chunk(
    doc_path: Path,
    numbered_text: str,
    *,
    client: Any,
    replace_graph: bool,
    current_graph: dict[str, Any],
    max_prompt_chars: int,
    chunk_chars: int,
    chunk_note: str,
) -> list[ProposalPatch]:
    from src.gearbox_analyst.capabilities.knowledge_compile.extractor import (
        _build_compile_user_message,
        _load_compact_excerpts,
    )
    from src.gearbox_analyst.capabilities.knowledge_compile.progress import log_compile

    excerpts = _load_compact_excerpts()
    excerpts["knowledge_graph.json"] = {
        "node_count": len(current_graph.get("nodes", [])),
        "edge_count": len(current_graph.get("edges", [])),
        "empty": knowledge_graph_is_empty(current_graph),
    }
    excerpts["reasoning.json"] = {"chain_count": _reasoning_chain_count()}

    if replace_graph or knowledge_graph_is_empty(current_graph):
        graph_instruction = "Build the knowledge_graph from scratch for this document section."
    else:
        graph_instruction = (
            "The knowledge graph already has nodes — extend reasoning_chains and bibliography only; "
            "return an empty nodes list in knowledge_graph."
        )

    system = (
        "You are building a wind-turbine gearbox diagnostic knowledge graph from engineering sources. "
        "Create nodes and edges linking sensors (AN3-AN10), metrics, failure modes, components, and sources. "
        "Add reasoning chains with source line citations (L{n}: line numbers from document_text). "
        f"Task: {graph_instruction} "
        "Output must match the JSON schema exactly."
        + GRAPH_BOOTSTRAP_SCHEMA
    )
    if chunk_note:
        system += f"\n\nDocument section: {chunk_note}"

    user = _build_compile_user_message(
        doc_path,
        numbered_text,
        "bootstrap_line_numbered",
        excerpts,
        max_doc_chars=chunk_chars,
        max_prompt_chars=max_prompt_chars,
    )
    log_compile(
        f"  LLM request: provider={client.provider} model={client.model} "
        f"prompt_chars={len(user):,} (waiting for response...)"
    )

    raw = client.complete(system, user, temperature=0.1)
    if not raw:
        raise RuntimeError(f"LLM returned no bootstrap extraction for {doc_path.name}")

    extraction = _parse_llm_json(raw)
    if not replace_graph and not knowledge_graph_is_empty(current_graph):
        extraction.pop("knowledge_graph", None)

    return _patches_from_bootstrap(extraction, source_doc=doc_path.name)


def should_bootstrap_graph(*, force: bool = False) -> bool:
    """True when active knowledge graph has no nodes or bootstrap is forced."""
    if force:
        return True
    from src.gearbox_analyst.capabilities.knowledge_compile.manifest import ACTIVE_DIR

    path = ACTIVE_DIR / "knowledge_graph.json"
    if not path.is_file():
        return True
    graph = json.loads(path.read_text(encoding="utf-8"))
    return knowledge_graph_is_empty(graph)

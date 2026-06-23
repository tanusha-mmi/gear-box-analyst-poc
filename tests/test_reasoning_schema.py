"""Tests for reasoning schema, line numbers, and knowledge graph seeding."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from src.gearbox_analyst.capabilities.knowledge_compile.apply import apply_proposal_to_dicts
from src.gearbox_analyst.capabilities.knowledge_compile.knowledge_schemas import (
    seed_knowledge_graph_from_rules,
    seed_reasoning_from_rules,
)
from src.gearbox_analyst.capabilities.knowledge_compile.line_numbered_text import (
    annotate_lines,
    format_line_ref,
)
from src.gearbox_analyst.capabilities.knowledge_compile.manifest import (
    ACTIVE_DIR,
    ensure_graph_and_reasoning_files,
    ensure_versioned_layout,
)
from src.gearbox_analyst.capabilities.knowledge_compile.proposal import (
    KnowledgeProposal,
    ProposalPatch,
)
from src.gearbox_analyst.capabilities.reasoning.evidence import EvidenceBundle, EvidenceItem
from src.gearbox_analyst.capabilities.reasoning.hypotheses import evaluate_hypotheses
from src.gearbox_analyst.capabilities.reasoning.reasoning_builder import (
    build_hypothesis_reasoning,
)
from src.gearbox_analyst.domain.models import Evidence, EvidenceStatus, Hypothesis
from src.gearbox_analyst.infrastructure.loaders.knowledge import load_knowledge


@pytest.fixture(autouse=True)
def _layout() -> None:
    ensure_versioned_layout()


def test_annotate_lines_prefixes_line_numbers() -> None:
    text = annotate_lines("alpha\nbeta")
    assert text.startswith("L1: alpha")
    assert "L2: beta" in text


def test_format_line_ref() -> None:
    assert format_line_ref(42) == "line 42"
    assert format_line_ref(10, 14) == "lines 10–14"


def test_seed_knowledge_graph_from_rules() -> None:
    rules = json.loads((ACTIVE_DIR / "hypothesis_rules.json").read_text(encoding="utf-8"))
    graph = seed_knowledge_graph_from_rules(rules)
    assert graph["nodes"]
    assert graph["edges"]
    assert any(node.get("type") == "sensor" for node in graph["nodes"])


def test_seed_reasoning_from_rules() -> None:
    rules = json.loads((ACTIVE_DIR / "hypothesis_rules.json").read_text(encoding="utf-8"))
    reasoning = seed_reasoning_from_rules(rules)
    assert "rule_hss_scuffing" in reasoning["chains"]
    chain = reasoning["chains"]["rule_hss_scuffing"]
    assert chain["summary"]
    assert chain["steps"]


def test_apply_reasoning_patch() -> None:
    base = {"reasoning.json": json.loads((ACTIVE_DIR / "reasoning.json").read_text(encoding="utf-8"))}
    proposal = KnowledgeProposal(
        proposal_id="test-reasoning",
        created_at="2026-01-01T00:00:00+00:00",
        source_documents=[],
        patches=[
            ProposalPatch(
                file="reasoning.json",
                operations=[
                    {
                        "op": "merge_dict",
                        "path": "chains",
                        "value": {
                            "rule_test": {
                                "summary": "Test chain",
                                "steps": [{"kind": "inference", "text": "Because X, conclude Y."}],
                                "source_citations": [
                                    {
                                        "source_id": "nrel_grc_benchmark",
                                        "document": "paper.pdf",
                                        "line_start": 100,
                                        "line_end": 105,
                                        "excerpt": "SER above 1 indicates scuffing",
                                    }
                                ],
                            }
                        },
                    }
                ],
            )
        ],
    )
    after = apply_proposal_to_dicts(proposal, base)
    chain = after["reasoning.json"]["chains"]["rule_test"]
    assert chain["source_citations"][0]["line_start"] == 100


def test_hypothesis_gets_reasoning_block() -> None:
    knowledge = load_knowledge()
    item = EvidenceItem(
        evidence_id="E012",
        evidence=Evidence(
            sensor_id="AN7",
            metric="ser_at_hss_gmf",
            value=7.07,
            threshold=1.0,
            status=EvidenceStatus.ALARM,
            tool_id="sideband_analysis",
        ),
    )
    bundle = EvidenceBundle(items=[item])
    hypotheses = evaluate_hypotheses(bundle, knowledge)
    top = next(h for h in hypotheses if h.rule_id == "rule_hss_scuffing")
    assert top.reasoning_block
    assert "rule_hss_scuffing" in top.reasoning_block or "scuffing" in top.reasoning_block.lower()


def test_build_hypothesis_reasoning_includes_line_citations(monkeypatch) -> None:
    knowledge = load_knowledge()
    chain = {
        "summary": "SER and GMF harmonics on AN7 indicate scuffing.",
        "steps": [{"kind": "inference", "text": "Elevated SER implies sideband activity."}],
        "source_citations": [
            {
                "source_id": "nrel_grc_benchmark",
                "document": "NREL Benchmark.pdf",
                "line_start": 220,
                "line_end": 225,
                "excerpt": "Sideband energy ratio (SER) above 1.0 at HSS GMF",
            }
        ],
    }
    monkeypatch.setattr(knowledge, "get_reasoning_chain", lambda rule_id: chain if rule_id == "rule_hss_scuffing" else None)

    hyp = Hypothesis(
        failure_mode_id="scuffing",
        failure_mode_name="Scuffing",
        component="HS-ST Gear Set",
        confidence="high",
        score=0.99,
        evidence_ids=["E012"],
        rule_id="rule_hss_scuffing",
        matched_conditions=["SER>1.0 on AN7"],
        source_ids=["nrel_grc_benchmark"],
    )
    block, citations = build_hypothesis_reasoning(hyp, knowledge, None)
    assert "lines 220" in block
    assert citations[0]["line_start"] == 220


def test_graph_and_reasoning_files_exist() -> None:
    ensure_graph_and_reasoning_files()
    assert (ACTIVE_DIR / "knowledge_graph.json").is_file()
    assert (ACTIVE_DIR / "reasoning.json").is_file()

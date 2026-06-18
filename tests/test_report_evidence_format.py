"""Tests for report evaluation proof formatting."""

from __future__ import annotations

from src.gearbox_analyst.capabilities.reasoning.evidence import EvidenceBundle, EvidenceItem
from src.gearbox_analyst.capabilities.reports.evidence_format import (
    describe_evidence_measurement,
    evaluation_proof_lines,
)
from src.gearbox_analyst.domain.case import CaseState
from src.gearbox_analyst.domain.models import Evidence, EvidenceStatus, Hypothesis
from src.gearbox_analyst.infrastructure.loaders.knowledge import load_knowledge


def test_evaluation_proof_lines_include_rule_conditions_and_sources() -> None:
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
    case = CaseState(evidence=EvidenceBundle(items=[item]))
    hyp = Hypothesis(
        failure_mode_id="scuffing",
        failure_mode_name="Scuffing",
        component="HS-ST Gear Set",
        confidence="high",
        score=0.99,
        evidence_ids=["E012"],
        rule_id="rule_hss_scuffing",
        matched_conditions=["SER>1.0 on AN7"],
        source_ids=["nrel_grc_benchmark", "nrel_failure_analysis_sr5000"],
    )

    lines = evaluation_proof_lines(hyp, case, knowledge)
    text = "\n".join(lines)

    assert "rule_hss_scuffing" in text
    assert "SER>1.0 on AN7" in text
    assert "E012" in text
    assert "ser_at_hss_gmf" in text
    assert "sideband_analysis" in text
    assert "nrel_grc_benchmark" in text
    assert "NREL Gearbox Reliability Collaborative" in text


def test_describe_evidence_measurement_includes_threshold() -> None:
    item = EvidenceItem(
        evidence_id="E001",
        evidence=Evidence(
            sensor_id="AN9",
            metric="HS-SH-B_BPFI",
            value=0.0724,
            baseline=0.0009,
            status=EvidenceStatus.ALARM,
            tool_id="bearing_frequencies",
        ),
    )
    text = describe_evidence_measurement(item)
    assert "AN9" in text
    assert "BPFI" in text
    assert "bearing_frequencies" in text

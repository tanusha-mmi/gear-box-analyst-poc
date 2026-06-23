"""Tests for planner hypothesis evaluation and executive summary depth."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

from src.gearbox_analyst.agent.planner import HeuristicPlanner, _executed
from src.gearbox_analyst.capabilities.reasoning.evidence import EvidenceBundle
from src.gearbox_analyst.capabilities.screening.screening import ScreeningResult, SensorScreening
from src.gearbox_analyst.domain.case import AgentAction, CaseState, ToolCall, ToolResult
from src.gearbox_analyst.domain.models import EvidenceStatus, GearboxCondition, Hypothesis, SignalBundle
from src.gearbox_analyst.infrastructure.loaders.knowledge import load_knowledge
from src.gearbox_analyst.infrastructure.llm.narrator import build_detailed_executive_summary


def _case_with_empty_hypotheses() -> CaseState:
    screening = ScreeningResult(
        source_path=Path("D1.mat"),
        sensors={
            "AN7": SensorScreening(
                "AN7", 3.7, 2.6, 1.65, 2.2, EvidenceStatus.NORMAL, 1.44
            ),
        },
    )
    case = CaseState(
        screening=screening,
        evidence=EvidenceBundle(items=[]),
        hypotheses=[],
        bundle=SignalBundle(
            source_path=Path("D1.mat"),
            condition=GearboxCondition.DAMAGED,
            hss_rpm=1800.0,
            sample_rate_hz=40_000,
            sensors={"AN7": __import__("numpy").zeros(10)},
        ),
    )
    case.actions.append(
        AgentAction(
            step=1,
            timestamp=datetime.now(timezone.utc).isoformat(),
            tool_call=ToolCall("evaluate_hypotheses", {}),
            result=ToolResult(True, "evaluate_hypotheses", message="Ranked 0 hypotheses"),
        )
    )
    return case


def test_planner_does_not_repeat_evaluate_hypotheses_after_empty_result() -> None:
    case = _case_with_empty_hypotheses()
    planner = HeuristicPlanner(load_knowledge())
    assert _executed(case, "evaluate_hypotheses")
    assert planner.next_action(case) is None


def test_build_detailed_executive_summary_includes_hypothesis_and_evidence() -> None:
    case = _case_with_empty_hypotheses()
    case.screening.sensors["AN3"] = SensorScreening(
        "AN3", 2.8, 1.1, 1.65, 2.2, EvidenceStatus.ALARM, 2.54
    )
    case.screening.sensors["AN9"] = SensorScreening(
        "AN9", 7.1, 2.0, 1.65, 2.2, EvidenceStatus.ALARM, 3.46
    )
    case.hypotheses = [
        Hypothesis(
            failure_mode_id="scuffing",
            failure_mode_name="Scuffing",
            component="HS-ST Gear Set",
            confidence="high",
            score=0.99,
            evidence_ids=["E012"],
            recommended_actions=["Inspect lubrication system"],
        ),
        Hypothesis(
            failure_mode_id="overheating",
            failure_mode_name="Bearing Overheating",
            component="HS-SH Downwind Bearings",
            confidence="high",
            score=0.99,
            evidence_ids=["E010"],
            recommended_actions=["Verify lubrication"],
        ),
    ]
    text = build_detailed_executive_summary(case)
    assert "Executive Summary" in text
    assert "Scuffing" in text
    assert "E012" in text
    assert "Runner-up" in text
    assert "Bearing Overheating" in text
    assert "Inspect lubrication system" in text

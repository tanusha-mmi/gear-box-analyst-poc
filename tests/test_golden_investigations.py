"""Golden agentic investigations — D1 scuffing, bearing signal, healthy baseline."""

from __future__ import annotations

from pathlib import Path

import pytest

from src.gearbox_analyst.agent.orchestrator import InvestigationOrchestrator
from src.gearbox_analyst.domain.constants import PROJECT_ROOT

D1 = PROJECT_ROOT / "data" / "Damaged" / "D1.mat"
D2 = PROJECT_ROOT / "data" / "Damaged" / "D2.mat"
H1 = PROJECT_ROOT / "data" / "Healthy" / "H1.mat"

requires_data = pytest.mark.skipif(
    not D1.is_file() or not H1.is_file(),
    reason="NREL .mat files not present under data/",
)


@pytest.fixture
def orchestrator() -> InvestigationOrchestrator:
    return InvestigationOrchestrator()


@requires_data
def test_d1_scuffing_primary_hypothesis(orchestrator: InvestigationOrchestrator) -> None:
    case = orchestrator.investigate(D1, persist=False, output_dir=None)
    assert case.status.value == "concluded"
    assert case.hypotheses, "expected ranked hypotheses"
    top = case.hypotheses[0]
    assert top.failure_mode_id == "scuffing"
    assert top.score >= 0.75
    assert "HS" in top.component.upper() or "hs" in top.component.lower()


@requires_data
@pytest.mark.skipif(not D2.is_file(), reason="D2.mat not present")
def test_d2_bearing_or_overheating_signal(orchestrator: InvestigationOrchestrator) -> None:
    """D2 — HS downwind bearing overheating (Table 5 damage #2)."""
    case = orchestrator.investigate(D2, persist=False, output_dir=None)
    assert case.status.value == "concluded"
    assert case.hypotheses
    top3_modes = {h.failure_mode_id for h in case.hypotheses[:3]}
    bearing_related = top3_modes & {
        "overheating",
        "bearing_damage",
        "dents",
        "assembly_damage",
    }
    assert bearing_related, f"expected bearing-related mode in top 3, got {top3_modes}"
    assert case.screening is not None
    assert "AN9" in (
        case.screening.alarm_sensors + case.screening.alert_sensors
    ), "AN9 should be elevated on D2"


@requires_data
def test_h1_healthy_no_high_confidence_damage(
    orchestrator: InvestigationOrchestrator,
) -> None:
    case = orchestrator.investigate(H1, persist=False, output_dir=None)
    assert case.status.value == "concluded"
    assert case.bundle is not None
    assert case.bundle.condition.value == "healthy"
    if case.hypotheses:
        top = case.hypotheses[0]
        assert not (
            top.confidence == "high" and top.score >= 0.75
        ), "healthy recording should not yield high-confidence damage hypothesis"


@requires_data
def test_d1_compare_trend_runs_when_an6_normal(
    orchestrator: InvestigationOrchestrator,
) -> None:
    case = orchestrator.investigate(D1, persist=False, output_dir=None)
    tools = [a.tool_call.tool_name for a in case.actions]
    assert "compare_trend" in tools
    assert case.trend_summary is not None
    assert case.trend_summary.get("recording_count", 0) >= 2

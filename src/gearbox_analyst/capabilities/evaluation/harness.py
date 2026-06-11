"""Batch evaluation of agentic investigations against NREL ground truth."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path

from src.gearbox_analyst.agent.orchestrator import InvestigationOrchestrator
from src.gearbox_analyst.capabilities.evaluation.ground_truth import (
    DamagedGroundTruth,
    load_damaged_ground_truth,
    normalize_component,
)
from src.gearbox_analyst.domain.case import CaseState, InvestigationStatus
from src.gearbox_analyst.domain.constants import (
    DAMAGED_DATA_DIR,
    HEALTHY_DATA_DIR,
    PROJECT_ROOT,
)
from src.gearbox_analyst.infrastructure.loaders import load_knowledge


@dataclass
class RecordingEvalResult:
    recording: str
    path: str
    condition: str
    investigation_status: str
    steps: int
    alarm_count: int
    alert_count: int
    top_failure_mode_id: str | None = None
    top_failure_mode_name: str | None = None
    top_component: str | None = None
    top_score: float | None = None
    top_confidence: str | None = None
    top_evidence_ids: list[str] = field(default_factory=list)
    top3_failure_modes: list[str] = field(default_factory=list)
    evidence_item_count: int = 0
    evidence_citation_coverage: float = 0.0
    failure_mode_hit: bool | None = None
    component_hit: bool | None = None
    top3_failure_recall: float | None = None
    healthy_pass: bool | None = None
    pass_overall: bool = False
    notes: list[str] = field(default_factory=list)


@dataclass
class EvalScorecard:
    generated_at: str
    planner_mode: str
    recordings: list[RecordingEvalResult]
    summary: dict[str, object] = field(default_factory=dict)

    def to_dict(self) -> dict[str, object]:
        return {
            "generated_at": self.generated_at,
            "planner_mode": self.planner_mode,
            "summary": self.summary,
            "recordings": [asdict(r) for r in self.recordings],
        }


def discover_recordings(
    *,
    healthy_dir: Path | None = None,
    damaged_dir: Path | None = None,
) -> list[Path]:
    healthy_dir = healthy_dir or HEALTHY_DATA_DIR
    damaged_dir = damaged_dir or DAMAGED_DATA_DIR
    paths: list[Path] = []
    if healthy_dir.is_dir():
        paths.extend(sorted(healthy_dir.glob("H*.mat")))
    if damaged_dir.is_dir():
        paths.extend(sorted(damaged_dir.glob("D*.mat")))
    return paths


def _evidence_coverage(case: CaseState) -> float:
    if not case.hypotheses or not case.evidence:
        return 0.0
    top = case.hypotheses[0]
    if not top.evidence_ids:
        return 0.0
    valid = case.evidence.by_id()
    found = sum(1 for eid in top.evidence_ids if eid in valid)
    return found / len(top.evidence_ids)


def _score_damaged(
    case: CaseState,
    ground_truth: DamagedGroundTruth,
) -> RecordingEvalResult:
    rec = case.primary_recording
    name = rec.name if rec else "unknown"
    screening = case.screening
    alarms = screening.alarm_sensors if screening else []
    alerts = screening.alert_sensors if screening else []

    result = RecordingEvalResult(
        recording=rec.stem if rec else name,
        path=str(rec) if rec else "",
        condition=case.bundle.condition.value if case.bundle else "unknown",
        investigation_status=case.status.value,
        steps=case.step_count,
        alarm_count=len(alarms),
        alert_count=len(alerts),
        evidence_item_count=len(case.evidence.items) if case.evidence else 0,
        evidence_citation_coverage=_evidence_coverage(case),
    )

    if case.status != InvestigationStatus.CONCLUDED:
        result.pass_overall = False
        result.notes.append(f"Investigation did not conclude: {case.status.value}")
        return result

    if not case.hypotheses:
        result.pass_overall = False
        result.notes.append("No hypotheses produced")
        return result

    top = case.hypotheses[0]
    result.top_failure_mode_id = top.failure_mode_id
    result.top_failure_mode_name = top.failure_mode_name
    result.top_component = top.component
    result.top_score = round(top.score, 4)
    result.top_confidence = top.confidence
    result.top_evidence_ids = list(top.evidence_ids)
    result.top3_failure_modes = [h.failure_mode_id for h in case.hypotheses[:3]]

    result.failure_mode_hit = top.failure_mode_id in ground_truth.failure_mode_ids
    norm_top = normalize_component(top.component)
    result.component_hit = any(
        normalize_component(name) in norm_top or norm_top in normalize_component(name)
        for name in ground_truth.component_names
    ) or any(cid in norm_top for cid in ground_truth.component_ids)

    hits = sum(
        1 for mode in result.top3_failure_modes if mode in ground_truth.failure_mode_ids
    )
    result.top3_failure_recall = hits / len(ground_truth.failure_mode_ids)

    result.pass_overall = bool(
        result.failure_mode_hit
        and result.evidence_citation_coverage >= 1.0
        and result.top_score is not None
        and result.top_score >= 0.55
    )
    if not result.failure_mode_hit:
        result.notes.append(
            f"Top failure '{top.failure_mode_id}' not in verified Table 5 set"
        )
    if result.evidence_citation_coverage < 1.0:
        result.notes.append("Top hypothesis cites missing evidence IDs")

    return result


def _score_healthy(
    case: CaseState,
    ground_truth: DamagedGroundTruth,
) -> RecordingEvalResult:
    rec = case.primary_recording
    screening = case.screening
    alarms = screening.alarm_sensors if screening else []
    alerts = screening.alert_sensors if screening else []

    result = RecordingEvalResult(
        recording=rec.stem if rec else "unknown",
        path=str(rec) if rec else "",
        condition="healthy",
        investigation_status=case.status.value,
        steps=case.step_count,
        alarm_count=len(alarms),
        alert_count=len(alerts),
        evidence_item_count=len(case.evidence.items) if case.evidence else 0,
        evidence_citation_coverage=_evidence_coverage(case),
    )

    if case.hypotheses:
        top = case.hypotheses[0]
        result.top_failure_mode_id = top.failure_mode_id
        result.top_failure_mode_name = top.failure_mode_name
        result.top_component = top.component
        result.top_score = round(top.score, 4)
        result.top_confidence = top.confidence
        result.top_evidence_ids = list(top.evidence_ids)

    false_positive_damage = bool(
        case.hypotheses
        and result.top_score is not None
        and result.top_score >= 0.75
        and result.top_failure_mode_id in ground_truth.failure_mode_ids
    )
    result.healthy_pass = (
        case.status == InvestigationStatus.CONCLUDED and not false_positive_damage
    )
    result.pass_overall = bool(result.healthy_pass)

    if false_positive_damage:
        result.notes.append(
            f"False positive: high-confidence Table 5 damage mode on healthy "
            f"({result.top_failure_mode_name}, score {result.top_score})"
        )
    if alarms:
        result.notes.append(
            f"Note: {len(alarms)} alarm sensor(s) on healthy recording (may be test variability)"
        )

    return result


def evaluate_recording(
    mat_path: Path,
    *,
    orchestrator: InvestigationOrchestrator,
    ground_truth: DamagedGroundTruth,
    planner_mode: str = "heuristic",
    write_report: bool = False,
    output_dir: Path | None = None,
    persist_case: bool = False,
) -> RecordingEvalResult:
    case = orchestrator.investigate(
        mat_path,
        planner_mode=planner_mode,
        output_dir=output_dir if write_report else None,
        persist=persist_case,
    )
    condition = case.bundle.condition.value if case.bundle else "unknown"
    if condition == "healthy":
        return _score_healthy(case, ground_truth)
    return _score_damaged(case, ground_truth)


def run_benchmark_eval(
    *,
    recordings: list[Path] | None = None,
    planner_mode: str = "heuristic",
    output_json: Path | None = None,
    write_reports: bool = False,
    reports_dir: Path | None = None,
    persist_cases: bool = False,
) -> EvalScorecard:
    knowledge = load_knowledge()
    ground_truth = load_damaged_ground_truth(knowledge)
    paths = recordings or discover_recordings()
    if not paths:
        raise FileNotFoundError("No H*.mat or D*.mat files found under data/")

    orchestrator = InvestigationOrchestrator()
    results: list[RecordingEvalResult] = []

    for mat_path in paths:
        if not mat_path.exists():
            continue
        results.append(
            evaluate_recording(
                mat_path,
                orchestrator=orchestrator,
                ground_truth=ground_truth,
                planner_mode=planner_mode,
                write_report=write_reports,
                output_dir=reports_dir,
                persist_case=persist_cases,
            )
        )

    damaged = [r for r in results if r.condition == "damaged"]
    healthy = [r for r in results if r.condition == "healthy"]

    summary: dict[str, object] = {
        "total_recordings": len(results),
        "damaged_count": len(damaged),
        "healthy_count": len(healthy),
        "damaged_pass_rate": (
            sum(1 for r in damaged if r.pass_overall) / len(damaged) if damaged else 0.0
        ),
        "healthy_pass_rate": (
            sum(1 for r in healthy if r.pass_overall) / len(healthy) if healthy else 0.0
        ),
        "failure_mode_hit_rate": (
            sum(1 for r in damaged if r.failure_mode_hit) / len(damaged)
            if damaged
            else 0.0
        ),
        "component_hit_rate": (
            sum(1 for r in damaged if r.component_hit) / len(damaged) if damaged else 0.0
        ),
        "mean_evidence_coverage": (
            sum(r.evidence_citation_coverage for r in results) / len(results)
            if results
            else 0.0
        ),
        "ground_truth_failure_modes": sorted(ground_truth.failure_mode_ids),
    }

    scorecard = EvalScorecard(
        generated_at=datetime.now(timezone.utc).isoformat(),
        planner_mode=planner_mode,
        recordings=results,
        summary=summary,
    )

    if output_json is None:
        output_json = PROJECT_ROOT / "reports" / "eval_results.json"
    output_json.parent.mkdir(parents=True, exist_ok=True)
    output_json.write_text(
        json.dumps(scorecard.to_dict(), indent=2) + "\n",
        encoding="utf-8",
    )
    return scorecard

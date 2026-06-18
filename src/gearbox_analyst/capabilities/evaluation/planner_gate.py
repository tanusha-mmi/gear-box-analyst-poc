"""Regression gate — LLM planner must pass heuristic baseline before use."""

from __future__ import annotations

import json
import os
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from src.gearbox_analyst.agent.orchestrator import InvestigationOrchestrator
from src.gearbox_analyst.capabilities.evaluation.harness import run_benchmark_eval
from src.gearbox_analyst.domain.constants import PLANNER_GATE_PATH


@dataclass
class PlannerGateThresholds:
    min_damaged_pass_rate: float = 0.90
    min_healthy_pass_rate: float = 0.90
    min_failure_mode_hit_rate: float = 0.90
    min_relative_to_heuristic: float = 0.95


@dataclass
class PlannerGateResult:
    generated_at: str
    passed: bool
    status: str
    heuristic_summary: dict[str, Any]
    llm_summary: dict[str, Any] | None
    thresholds: dict[str, float]
    notes: list[str]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _extract_metrics(summary: dict[str, Any]) -> dict[str, float]:
    return {
        "damaged_pass_rate": float(summary.get("damaged_pass_rate", 0)),
        "healthy_pass_rate": float(summary.get("healthy_pass_rate", 0)),
        "failure_mode_hit_rate": float(summary.get("failure_mode_hit_rate", 0)),
        "component_hit_rate": float(summary.get("component_hit_rate", 0)),
    }


def run_planner_gate(
    *,
    output_path: Path | None = None,
    thresholds: PlannerGateThresholds | None = None,
) -> PlannerGateResult:
    """
    Run heuristic + LLM benchmark evals and decide if LLM planner is approved.

    Requires OLLAMA_API_KEY or local Ollama for the LLM leg; without it status is ``skipped``.
    """
    thresholds = thresholds or PlannerGateThresholds()
    output_path = output_path or PLANNER_GATE_PATH
    notes: list[str] = []

    heuristic_card = run_benchmark_eval(
        planner_mode="heuristic",
        output_json=None,
    )
    heuristic_metrics = _extract_metrics(heuristic_card.summary)

    from src.gearbox_analyst.infrastructure.llm.config import llm_configured, missing_llm_key_message

    if not llm_configured():
        result = PlannerGateResult(
            generated_at=datetime.now(timezone.utc).isoformat(),
            passed=False,
            status="skipped",
            heuristic_summary=heuristic_metrics,
            llm_summary=None,
            thresholds=asdict(thresholds),
            notes=[f"{missing_llm_key_message()} — LLM planner gate skipped"],
        )
        _write_gate(result, output_path)
        return result

    llm_card = run_benchmark_eval(
        planner_mode="llm",
        output_json=None,
    )
    llm_metrics = _extract_metrics(llm_card.summary)

    passed = True
    for key, minimum in (
        ("damaged_pass_rate", thresholds.min_damaged_pass_rate),
        ("healthy_pass_rate", thresholds.min_healthy_pass_rate),
        ("failure_mode_hit_rate", thresholds.min_failure_mode_hit_rate),
    ):
        if llm_metrics[key] < minimum:
            passed = False
            notes.append(f"LLM {key} {llm_metrics[key]:.0%} < minimum {minimum:.0%}")

    for key in ("damaged_pass_rate", "healthy_pass_rate", "failure_mode_hit_rate"):
        heuristic_val = heuristic_metrics[key]
        if heuristic_val > 0 and llm_metrics[key] < heuristic_val * thresholds.min_relative_to_heuristic:
            passed = False
            notes.append(
                f"LLM {key} {llm_metrics[key]:.0%} below "
                f"{thresholds.min_relative_to_heuristic:.0%} of heuristic ({heuristic_val:.0%})"
            )

    if passed:
        notes.append("LLM planner approved for use")

    result = PlannerGateResult(
        generated_at=datetime.now(timezone.utc).isoformat(),
        passed=passed,
        status="passed" if passed else "failed",
        heuristic_summary=heuristic_metrics,
        llm_summary=llm_metrics,
        thresholds=asdict(thresholds),
        notes=notes,
    )
    _write_gate(result, output_path)
    return result


def _write_gate(result: PlannerGateResult, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(result.to_dict(), indent=2) + "\n", encoding="utf-8")


def load_planner_gate(path: Path | None = None) -> PlannerGateResult | None:
    path = path or PLANNER_GATE_PATH
    if not path.is_file():
        return None
    data = json.loads(path.read_text(encoding="utf-8"))
    return PlannerGateResult(
        generated_at=data["generated_at"],
        passed=bool(data["passed"]),
        status=data["status"],
        heuristic_summary=data.get("heuristic_summary", {}),
        llm_summary=data.get("llm_summary"),
        thresholds=data.get("thresholds", {}),
        notes=data.get("notes", []),
    )


def llm_planner_approved(*, force: bool | None = None) -> tuple[bool, str]:
    """
    Whether ``--planner llm`` may run without falling back to heuristic.

    Set ``ANALYST_FORCE_LLM=1`` to bypass the gate (explicit opt-in).
    """
    if force is True or os.environ.get("ANALYST_FORCE_LLM", "").strip() in ("1", "true", "yes"):
        return True, "ANALYST_FORCE_LLM set"

    gate = load_planner_gate()
    if gate is None:
        return False, "No planner_gate.json — run: py -m src.gearbox_analyst planner-gate"
    if gate.status == "skipped":
        return False, "Gate skipped (no API key when gate was run)"
    if gate.passed:
        return True, f"Gate passed ({gate.generated_at})"
    return False, f"Gate failed: {'; '.join(gate.notes)}"

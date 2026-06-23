"""Hypothesis engine — match evidence against hypothesis_rules.json."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from src.gearbox_analyst.domain.models import EvidenceStatus, Hypothesis
from src.gearbox_analyst.infrastructure.loaders.knowledge import KnowledgeStore
from src.gearbox_analyst.capabilities.screening.screening import ScreeningResult
from src.gearbox_analyst.capabilities.reasoning.evidence import EvidenceBundle, EvidenceItem, _bearing_metric_keys
from src.gearbox_analyst.capabilities.reasoning.failure_knowledge import enrich_hypothesis

CONFIDENCE_BASE_SCORES = {
    "low": 0.35,
    "medium": 0.55,
    "high": 0.75,
    "verified": 0.95,
}


@dataclass
class RuleEvaluation:
    """Outcome of evaluating one hypothesis rule."""

    rule_id: str
    matched: bool
    failure_modes: list[str]
    component: str
    confidence: str
    score: float
    matched_conditions: list[str] = field(default_factory=list)
    evidence_ids: list[str] = field(default_factory=list)
    notes: str = ""


def evaluate_hypotheses(
    evidence: EvidenceBundle,
    knowledge: KnowledgeStore,
    screening: ScreeningResult | None = None,
) -> list[Hypothesis]:
    """
    Evaluate all hypothesis rules and return ranked hypotheses.

    Rules with multiple failure modes produce one hypothesis per mode, scored
    from matched evidence and confidence_if_matched.
    """
    rules = knowledge.raw("hypothesis_rules.json")["hypothesis_rules"]
    weights = knowledge.raw("hypothesis_rules.json")["evidence_weights"]
    evaluations: list[RuleEvaluation] = []

    for rule in rules:
        evaluation = _evaluate_rule(rule, evidence, knowledge, screening, weights)
        if evaluation.matched:
            evaluations.append(evaluation)

    evaluations.sort(key=lambda item: item.score, reverse=True)

    hypotheses: list[Hypothesis] = []
    for evaluation in evaluations:
        rule = knowledge.get_hypothesis_rule(evaluation.rule_id) or {}
        source_ids = list(rule.get("source_ids", []))
        for failure_mode in evaluation.failure_modes:
            hypothesis = Hypothesis(
                failure_mode_id=failure_mode,
                failure_mode_name=failure_mode,
                component=evaluation.component,
                confidence=evaluation.confidence,
                score=evaluation.score,
                evidence_ids=list(evaluation.evidence_ids),
                rule_id=evaluation.rule_id,
                matched_conditions=list(evaluation.matched_conditions),
                source_ids=source_ids,
            )
            enrich_hypothesis(hypothesis, knowledge, rule_id=evaluation.rule_id)
            from src.gearbox_analyst.capabilities.reasoning.reasoning_builder import (
                attach_reasoning_to_hypothesis,
            )

            attach_reasoning_to_hypothesis(hypothesis, knowledge, evidence)
            hypotheses.append(hypothesis)

    hypotheses.sort(key=lambda item: item.score, reverse=True)
    return hypotheses


def _evaluate_rule(
    rule: dict[str, Any],
    evidence: EvidenceBundle,
    knowledge: KnowledgeStore,
    screening: ScreeningResult | None,
    weights: dict[str, float],
) -> RuleEvaluation:
    pattern = rule.get("evidence_pattern", {})
    sensors = pattern.get("sensors", [])
    conditions = pattern.get("conditions", [])
    failure_modes = rule.get("failure_mode", [])
    if isinstance(failure_modes, str):
        failure_modes = [failure_modes]

    if conditions and not all(isinstance(c, dict) for c in conditions):
        return RuleEvaluation(
            rule_id=rule["id"],
            matched=False,
            failure_modes=failure_modes,
            component=rule.get("component", ""),
            confidence=rule.get("confidence_if_matched", "low"),
            score=0.0,
            notes="Malformed evidence_pattern.conditions (expected metric objects)",
        )

    matched_conditions: list[str] = []
    evidence_ids: list[str] = []
    required_conditions = [c for c in conditions if not c.get("optional")]
    optional_conditions = [c for c in conditions if c.get("optional")]

    for condition in required_conditions:
        ok, cond_label, cond_evidence = _check_condition(
            condition, sensors, evidence, knowledge
        )
        if not ok:
            return RuleEvaluation(
                rule_id=rule["id"],
                matched=False,
                failure_modes=failure_modes,
                component=rule.get("component", ""),
                confidence=rule.get("confidence_if_matched", "low"),
                score=0.0,
            )
        matched_conditions.append(cond_label)
        evidence_ids.extend(cond_evidence)

    for condition in optional_conditions:
        ok, cond_label, cond_evidence = _check_condition(
            condition, sensors, evidence, knowledge
        )
        if ok:
            matched_conditions.append(cond_label)
            evidence_ids.extend(cond_evidence)

    minimum_agreement = rule.get("minimum_sensor_agreement")
    if minimum_agreement:
        agreeing = _count_agreeing_sensors(sensors, evidence, required_conditions, knowledge)
        if agreeing < minimum_agreement:
            return RuleEvaluation(
                rule_id=rule["id"],
                matched=False,
                failure_modes=failure_modes,
                component=rule.get("component", ""),
                confidence=rule.get("confidence_if_matched", "low"),
                score=0.0,
            )

    confidence = rule.get("confidence_if_matched", "low")
    score = _score_rule(
        confidence=confidence,
        matched_conditions=matched_conditions,
        evidence_ids=evidence_ids,
        weights=weights,
        screening=screening,
        sensors=sensors,
    )

    return RuleEvaluation(
        rule_id=rule["id"],
        matched=True,
        failure_modes=failure_modes,
        component=rule.get("component", ""),
        confidence=confidence,
        score=score,
        matched_conditions=matched_conditions,
        evidence_ids=_unique(evidence_ids),
        notes=rule.get("note", ""),
    )


def _check_condition(
    condition: dict[str, Any],
    sensors: list[str],
    evidence: EvidenceBundle,
    knowledge: KnowledgeStore,
) -> tuple[bool, str, list[str]]:
    metric = condition.get("metric", "")

    if metric == "SER":
        return _check_ser_condition(condition, sensors, evidence)

    if metric == "BPFI_or_BPFO_peak":
        return _check_bpfi_or_bpfo(condition, sensors, evidence)

    if metric == "BPFI_peak":
        return _check_bpfi_peak(condition, sensors, evidence)

    if metric == "gmf_660_hz_harmonics_elevated":
        return _check_hss_gmf_or_ser_proxy(sensors, evidence)

    if metric == "gmf_172_5_hz_energy_elevated":
        return _check_gmf_elevated(
            sensors, evidence, ("ims_gmf_172_5_hz", "ims_gmf_energy"), default_sensor="AN6"
        )

    if metric == "gmf_36_45_hz_or_harmonics_elevated":
        return _check_gmf_elevated(
            sensors,
            evidence,
            ("planetary_gmf_36_45_hz", "planetary_gmf_36_45_hz_energy"),
            default_sensor="AN3",
        )

    if metric == "filtered_kurtosis_8_18khz_elevated":
        return _check_envelope_elevated(sensors, evidence, "envelope_8_18_khz_energy")

    if metric == "2x_shaft_order_elevated":
        return _check_shaft_order(sensors, evidence, "2x_0_74_hz", "shaft_2x_energy")

    if metric == "2x_gmf_prominent":
        return _check_any_elevated(sensors, evidence, ("hss_gmf_660_hz", "hss_gmf_energy"))

    if metric == "1x_shaft_order_dominant":
        return _check_shaft_1x_dominant(sensors, evidence)

    if condition.get("value") is True:
        return False, metric, []

    return False, metric, []


def _check_ser_condition(
    condition: dict[str, Any],
    sensors: list[str],
    evidence: EvidenceBundle,
) -> tuple[bool, str, list[str]]:
    threshold = float(condition.get("value", 1.0))
    operator = condition.get("operator", ">")
    target_sensors = sensors or ["AN7"]

    for sensor_id in target_sensors:
        for item in evidence.find(sensor_id=sensor_id, metric="ser_at_hss_gmf"):
            value = item.evidence.value
            if value is None:
                continue
            if operator == ">" and value > threshold:
                return True, f"SER>{threshold} on {sensor_id}", [item.evidence_id]
            if item.evidence.status in (EvidenceStatus.ALERT, EvidenceStatus.ALARM):
                return True, f"SER elevated on {sensor_id}", [item.evidence_id]

    return False, "SER", []


def _check_bpfi_or_bpfo(
    condition: dict[str, Any],
    sensors: list[str],
    evidence: EvidenceBundle,
) -> tuple[bool, str, list[str]]:
    bearing_ids = condition.get("bearing_ids", [])
    target_sensors = sensors or ["AN9"]
    matched_ids: list[str] = []

    for sensor_id in target_sensors:
        for bearing_id in bearing_ids:
            bpfi, bpfo = _bearing_metric_keys(bearing_id)
            for metric in (bpfi, bpfo):
                for item in evidence.find(sensor_id=sensor_id, metric=metric):
                    if item.evidence.status in (EvidenceStatus.ALERT, EvidenceStatus.ALARM):
                        matched_ids.append(item.evidence_id)
                        return (
                            True,
                            f"{metric} elevated on {sensor_id}",
                            matched_ids,
                        )
    return False, "BPFI_or_BPFO_peak", []


def _check_bpfi_peak(
    condition: dict[str, Any],
    sensors: list[str],
    evidence: EvidenceBundle,
) -> tuple[bool, str, list[str]]:
    bearing_id = condition.get("bearing_id", "")
    metric = f"{bearing_id}_BPFI"
    target_sensors = sensors or ["AN10"]

    for sensor_id in target_sensors:
        for item in evidence.find(sensor_id=sensor_id, metric=metric):
            if item.evidence.status in (EvidenceStatus.ALERT, EvidenceStatus.ALARM):
                return True, f"{metric} elevated on {sensor_id}", [item.evidence_id]

    return False, "BPFI_peak", []


def _check_hss_gmf_or_ser_proxy(
    sensors: list[str],
    evidence: EvidenceBundle,
) -> tuple[bool, str, list[str]]:
    """
    HSS GMF elevation, or severe SER as proxy (NREL: SER > 3 favors scuffing).
    """
    ok, label, ids = _check_gmf_elevated(
        sensors, evidence, ("hss_gmf_660_hz", "hss_gmf_energy"), default_sensor="AN7"
    )
    if ok:
        return ok, label, ids

    target_sensors = sensors or ["AN7"]
    for sensor_id in target_sensors:
        for item in evidence.find(sensor_id=sensor_id, metric="ser_at_hss_gmf"):
            value = item.evidence.value
            if value is not None and value > 3.0:
                return (
                    True,
                    f"SER>{value:.1f} implies HSS GMF sideband activity on {sensor_id}",
                    [item.evidence_id],
                )
    return False, "gmf_660_hz_harmonics_elevated", []


def _check_gmf_elevated(
    sensors: list[str],
    evidence: EvidenceBundle,
    metric_names: tuple[str, ...],
    default_sensor: str,
) -> tuple[bool, str, list[str]]:
    target_sensors = sensors or [default_sensor]
    for sensor_id in target_sensors:
        for metric in metric_names:
            for item in evidence.find(sensor_id=sensor_id, metric=metric):
                if item.evidence.status in (EvidenceStatus.ALERT, EvidenceStatus.ALARM):
                    return True, f"{metric} elevated on {sensor_id}", [item.evidence_id]
    return False, metric_names[0], []


def _check_envelope_elevated(
    sensors: list[str],
    evidence: EvidenceBundle,
    metric: str,
) -> tuple[bool, str, list[str]]:
    for sensor_id in sensors:
        for item in evidence.find(sensor_id=sensor_id, metric=metric):
            if item.evidence.status in (EvidenceStatus.ALERT, EvidenceStatus.ALARM):
                return True, f"{metric} elevated on {sensor_id}", [item.evidence_id]
    return False, metric, []


def _check_shaft_order(
    sensors: list[str],
    evidence: EvidenceBundle,
    baseline_metric: str,
    analysis_metric: str,
) -> tuple[bool, str, list[str]]:
    for sensor_id in sensors:
        for metric in (baseline_metric, analysis_metric):
            for item in evidence.find(sensor_id=sensor_id, metric=metric):
                if item.evidence.status in (EvidenceStatus.ALERT, EvidenceStatus.ALARM):
                    return True, f"{metric} elevated on {sensor_id}", [item.evidence_id]
    return False, baseline_metric, []


def _check_any_elevated(
    sensors: list[str],
    evidence: EvidenceBundle,
    metrics: tuple[str, ...],
) -> tuple[bool, str, list[str]]:
    for sensor_id in sensors:
        for metric in metrics:
            if evidence.has_elevated(sensor_id, metric):
                item = evidence.find(sensor_id=sensor_id, metric=metric)[0]
                return True, f"{metric} elevated on {sensor_id}", [item.evidence_id]
    return False, metrics[0], []


def _check_shaft_1x_dominant(
    sensors: list[str],
    evidence: EvidenceBundle,
) -> tuple[bool, str, list[str]]:
    for sensor_id in sensors:
        one_x = evidence.metric_value(sensor_id, "1x_0_37_hz")
        two_x = evidence.metric_value(sensor_id, "2x_0_74_hz")
        if one_x is None:
            one_x = evidence.metric_value(sensor_id, "shaft_1x_energy")
        if two_x is None:
            two_x = evidence.metric_value(sensor_id, "shaft_2x_energy")
        if one_x is not None and (two_x is None or one_x > two_x * 1.25):
            item = evidence.find(sensor_id=sensor_id, metric="1x_0_37_hz")
            if not item:
                item = evidence.find(sensor_id=sensor_id, metric="shaft_1x_energy")
            if item:
                return True, f"1x dominant on {sensor_id}", [item[0].evidence_id]
    return False, "1x_shaft_order_dominant", []


def _count_agreeing_sensors(
    sensors: list[str],
    evidence: EvidenceBundle,
    conditions: list[dict[str, Any]],
    knowledge: KnowledgeStore,
) -> int:
    agreeing = 0
    for sensor_id in sensors:
        sensor_ok = True
        for condition in conditions:
            ok, _, _ = _check_condition(condition, [sensor_id], evidence, knowledge)
            if not ok:
                sensor_ok = False
                break
        if sensor_ok:
            agreeing += 1
    return agreeing


def _score_rule(
    confidence: str,
    matched_conditions: list[str],
    evidence_ids: list[str],
    weights: dict[str, float],
    screening: ScreeningResult | None,
    sensors: list[str],
) -> float:
    score = CONFIDENCE_BASE_SCORES.get(confidence, 0.4)
    score += len(matched_conditions) * 0.05
    score += len(evidence_ids) * weights.get("baseline_exceeded", 0.1) * 0.25

    if any("SER" in label for label in matched_conditions):
        score += weights.get("ser_above_threshold", 0.8) * 0.15
    if any("BPFI" in label or "BPFO" in label for label in matched_conditions):
        score += weights.get("envelope_bearing_peak", 0.7) * 0.15

    if screening:
        flagged = set(screening.flagged_sensors)
        overlap = len(flagged.intersection(sensors))
        if overlap >= 2:
            score += weights.get("multi_sensor_agreement", 0.6) * 0.1
        elif overlap == 1:
            score += weights.get("single_sensor_elevated", 0.3) * 0.05

    return min(score, 0.99)


def _unique(values: list[str]) -> list[str]:
    seen: set[str] = set()
    unique: list[str] = []
    for value in values:
        if value in seen:
            continue
        seen.add(value)
        unique.append(value)
    return unique

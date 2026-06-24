"""Gear vs bearing and related disambiguation notes for reports."""

from __future__ import annotations

from src.gearbox_analyst.domain.case import CaseState
from src.gearbox_analyst.domain.models import EvidenceStatus
from src.gearbox_analyst.infrastructure.loaders.knowledge import KnowledgeStore

GEAR_MODES = frozenset(
    {"scuffing", "polishing_wear", "fretting_corrosion", "gear_wear", "surface_fatigue"}
)
BEARING_MODES = frozenset(
    {"bearing_damage", "overheating", "dents", "assembly_damage"}
)


def build_disambiguation_notes(
    case: CaseState,
    knowledge: KnowledgeStore,
) -> list[str]:
    """Apply hypothesis_rules disambiguation_matrix using collected evidence."""
    if not case.hypotheses or not case.evidence:
        return []

    notes: list[str] = []
    matrix = knowledge.raw("hypothesis_rules.json").get("disambiguation_matrix", {})
    top_modes = {h.failure_mode_id for h in case.hypotheses[:5]}

    gear_ranked = top_modes & GEAR_MODES
    bearing_ranked = top_modes & BEARING_MODES

    if gear_ranked and bearing_ranked:
        notes.append(
            "Gear and bearing failure modes both rank highly — "
            "dual pathology is plausible on this benchmark gearbox (oil starvation history)."
        )
        gear_rules = matrix.get("gear_vs_bearing", {})
        if gear_rules.get("favor_gear"):
            notes.append(f"Gear indicators: {', '.join(gear_rules['favor_gear'])}")
        if gear_rules.get("favor_bearing"):
            notes.append(f"Bearing indicators: {', '.join(gear_rules['favor_bearing'])}")

        bearing_evidence = [
            item
            for item in case.evidence.items
            if any(
                key in item.evidence.metric.upper()
                for key in ("BPFI", "BPFO", "BSF", "FTF")
            )
            and item.evidence.status in (EvidenceStatus.ALERT, EvidenceStatus.ALARM)
        ]
        ser_evidence = [
            item
            for item in case.evidence.items
            if "ser" in item.evidence.metric.lower()
            and item.evidence.status in (EvidenceStatus.ALERT, EvidenceStatus.ALARM)
        ]

        if bearing_evidence:
            from src.gearbox_analyst.capabilities.reports.evidence_format import (
                describe_evidence_measurement,
            )

            summaries = [
                f"{item.evidence_id} ({describe_evidence_measurement(item, knowledge)})"
                for item in bearing_evidence[:4]
            ]
            notes.append(
                "Bearing envelope evidence supports bearing-related hypotheses: "
                + "; ".join(summaries)
                + "."
            )
        if ser_evidence:
            from src.gearbox_analyst.capabilities.reports.evidence_format import (
                describe_evidence_measurement,
            )

            summaries = [
                f"{item.evidence_id} ({describe_evidence_measurement(item, knowledge)})"
                for item in ser_evidence[:2]
            ]
            notes.append(
                "SER evidence supports gear mesh / scuffing hypotheses: "
                + "; ".join(summaries)
                + "."
            )

    if "scuffing" in top_modes and "polishing_wear" in top_modes:
        scuff_polish = matrix.get("scuffing_vs_polishing_wear", {})
        if scuff_polish:
            notes.append(
                "Scuffing vs polishing wear: "
                f"favor scuffing if {', '.join(scuff_polish.get('favor_scuffing', []))}; "
                f"favor polishing if {', '.join(scuff_polish.get('favor_polishing', []))}."
            )

    return notes

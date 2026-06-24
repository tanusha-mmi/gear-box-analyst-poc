"""Load and query the JSON knowledge base."""

from __future__ import annotations

import json
from copy import deepcopy
from pathlib import Path
from typing import Any

from src.gearbox_analyst.domain.constants import KNOWLEDGE_DIR
from src.gearbox_analyst.capabilities.knowledge_compile.manifest import (
    KNOWLEDGE_FILES,
    active_knowledge_dir,
    ensure_versioned_layout,
)

STAGE_GMF_KEYS = {
    "planetary_stage": "planet_to_ring",
    "intermediate_stage": "sun_shaft_to_intermediate",
    "high_speed_stage": "intermediate_to_hss",
}


class KnowledgeStore:
    """
    In-memory knowledge base for the analyst pipeline.

    Loads engineering reference JSON once; analysis and reasoning ask this
    object for frequencies, failure definitions, and sensor mappings.
    """

    def __init__(self, knowledge_dir: Path | None = None) -> None:
        if knowledge_dir is None:
            ensure_versioned_layout()
            knowledge_dir = active_knowledge_dir()
        self.knowledge_dir = knowledge_dir
        self._manifest = ensure_versioned_layout()
        self._data: dict[str, Any] = {}
        self._load_all()
        self._resolve_bearing_inherits()

    @property
    def knowledge_version(self) -> str:
        return self._manifest.active_version

    def _load_all(self) -> None:
        for filename in KNOWLEDGE_FILES:
            path = self.knowledge_dir / filename
            if not path.exists():
                raise FileNotFoundError(f"Missing knowledge file: {path}")
            with path.open(encoding="utf-8") as handle:
                self._data[filename] = json.load(handle)

    def _resolve_bearing_inherits(self) -> None:
        """Expand bearing entries that use \"inherits\" to point at parent defect freqs."""
        bearings = self._data["frequency_reference.json"]["bearing_defect_frequencies"]
        changed = True
        while changed:
            changed = False
            for bearing_id, entry in list(bearings.items()):
                if not isinstance(entry, dict):
                    continue
                parent_id = entry.get("inherits")
                if not parent_id or "hz_at_1800" in entry:
                    continue
                parent = bearings.get(parent_id)
                if parent and "hz_at_1800" in parent:
                    entry["hz_at_1800"] = deepcopy(parent["hz_at_1800"])
                    if "hz_at_1200" in parent:
                        entry["hz_at_1200"] = deepcopy(parent["hz_at_1200"])
                    changed = True

    @property
    def loaded_file_count(self) -> int:
        return len(self._data)

    def raw(self, filename: str) -> Any:
        """Return parsed JSON for a knowledge filename."""
        if filename not in self._data:
            raise KeyError(f"Knowledge file not loaded: {filename}")
        return self._data[filename]

    @property
    def failure_mode_aliases(self) -> dict[str, str]:
        return self.raw("gear_failures.json").get("failure_mode_aliases", {})

    def normalize_failure_mode(self, name: str) -> str:
        """Map display names (Scuffing) to ids (scuffing)."""
        if name in self.failure_mode_aliases:
            return self.failure_mode_aliases[name]
        return name.lower().replace(" ", "_")

    def get_failure_mode(self, failure_id: str) -> dict[str, Any]:
        modes = self.raw("gear_failures.json")["failure_modes"]
        key = self.normalize_failure_mode(failure_id)
        if key not in modes:
            raise KeyError(f"Unknown failure mode: {failure_id}")
        return modes[key]

    def get_sensor_stage(self, sensor_id: str) -> str:
        mapping = self.raw("gearbox_kinematics.json")["sensor_to_stage_mapping"]
        return mapping[sensor_id]

    def get_sensors_for_stage(self, stage_id: str) -> list[str]:
        registry = self.raw("component_registry.json")["stages"]
        if stage_id not in registry:
            raise KeyError(f"Unknown stage: {stage_id}")
        sensors = list(registry[stage_id].get("sensors_primary", []))
        sensors.extend(registry[stage_id].get("sensors_influenced", []))
        return sensors

    def _operating_point_key(self, hss_rpm: float) -> str:
        """Pick 1800 or 1200 rpm frequency column based on shaft speed."""
        if abs(hss_rpm - 1200) < abs(hss_rpm - 1800):
            return "hz_at_1200"
        return "hz_at_1800"

    def get_gmf_hz(self, stage_id: str, hss_rpm: float = 1800.0) -> float:
        """Gear mesh frequency (Hz) for a stage at the given HSS speed."""
        mesh_key = STAGE_GMF_KEYS.get(stage_id)
        if not mesh_key:
            raise KeyError(f"No GMF mapping for stage: {stage_id}")
        mesh = self.raw("frequency_reference.json")["gear_mesh_frequencies"][mesh_key]
        op_key = self._operating_point_key(hss_rpm)
        return float(mesh[op_key])

    def get_gmf_for_sensor(self, sensor_id: str, hss_rpm: float = 1800.0) -> list[tuple[str, float]]:
        """Return (stage_id, gmf_hz) pairs relevant to a sensor."""
        stage = self.get_sensor_stage(sensor_id)
        results: list[tuple[str, float]] = []

        for mesh in self.raw("frequency_reference.json")["gear_mesh_frequencies"].values():
            if sensor_id in mesh.get("sensors", []) or mesh.get("stage") == stage:
                op_key = self._operating_point_key(hss_rpm)
                hz = mesh.get(op_key)
                if hz is not None:
                    results.append((mesh.get("stage", "unknown"), float(hz)))

        if not results and stage in STAGE_GMF_KEYS:
            results.append((stage, self.get_gmf_hz(stage, hss_rpm)))

        return results

    def get_bearing_frequencies(
        self,
        bearing_id: str,
        hss_rpm: float = 1800.0,
    ) -> dict[str, float]:
        """Bearing defect frequencies in Hz (BPFO, BPFI, BSF, FTF naming in JSON)."""
        bearings = self.raw("frequency_reference.json")["bearing_defect_frequencies"]
        if bearing_id not in bearings:
            raise KeyError(f"Unknown bearing id: {bearing_id}")
        entry = bearings[bearing_id]
        op_key = self._operating_point_key(hss_rpm)
        freqs = entry.get(op_key) or entry.get("hz_at_1800")
        if not freqs:
            parent = entry.get("inherits")
            if parent:
                return self.get_bearing_frequencies(parent, hss_rpm)
            raise KeyError(f"No frequencies for bearing: {bearing_id}")
        return dict(freqs)

    def get_bearings_for_sensor(self, sensor_id: str) -> list[str]:
        """Bearing catalog IDs monitored by a sensor."""
        bearings = self.raw("frequency_reference.json")["bearing_defect_frequencies"]
        return [
            bid
            for bid, entry in bearings.items()
            if sensor_id in entry.get("monitored_by_sensors", [])
        ]

    def get_tool_config(self, tool_id: str) -> dict[str, Any]:
        tools = self.raw("analysis_tool_catalog.json")["tools"]
        if tool_id not in tools:
            raise KeyError(f"Unknown analysis tool: {tool_id}")
        return tools[tool_id]

    def get_data_loader_metadata(self) -> dict[str, Any]:
        return self.raw("data_loader_metadata.json")

    def get_source(self, source_id: str) -> dict[str, Any]:
        sources = self.raw("sources_bibliography.json")["sources"]
        if source_id not in sources:
            return {"id": source_id, "title": source_id.replace("_", " ")}
        return {"id": source_id, **sources[source_id]}

    def resolve_sources(self, source_ids: list[str]) -> list[dict[str, Any]]:
        return [self.get_source(sid) for sid in source_ids]

    def get_hypothesis_rule(self, rule_id: str) -> dict[str, Any] | None:
        for rule in self.raw("hypothesis_rules.json")["hypothesis_rules"]:
            if rule.get("id") == rule_id:
                return rule
        return None

    def sources_for_failure_mode(self, failure_mode_id: str) -> list[dict[str, Any]]:
        """Collect bibliography entries for rules matching a failure mode id."""
        normalized = self.normalize_failure_mode(failure_mode_id)
        source_ids: list[str] = []
        for rule in self.raw("hypothesis_rules.json")["hypothesis_rules"]:
            modes = rule.get("failure_mode", [])
            if isinstance(modes, str):
                modes = [modes]
            mode_ids = [self.normalize_failure_mode(m) for m in modes]
            if normalized in mode_ids:
                source_ids.extend(rule.get("source_ids", []))
        unique = list(dict.fromkeys(source_ids))
        return self.resolve_sources(unique) if unique else []

    def get_reasoning_chain(self, rule_id: str) -> dict[str, Any] | None:
        chains = self.raw("reasoning.json").get("chains", {})
        chain = chains.get(rule_id)
        return chain if isinstance(chain, dict) else None

    def get_source_for_metric(self, metric: str, tool_id: str = "") -> dict[str, Any] | None:
        """Get source citation info for a measurement metric (from reasoning.json chains)."""
        # Map metrics to their primary reasoning rule and specific line references
        metric_to_rule = {
            "ser_at_hss_gmf": ("high_speed_scuffing_rule", None),
            "hss_gmf_660_hz": ("high_speed_scuffing_rule", None),
            "ims_gmf_172_5_hz": ("ims_weak_signature_rule", None),
            "planetary_gmf_36_45_hz": ("planetary_ring_sun", None),
            "HS-SH-B_BPFI": ("bearing_defect_envelope_rule", None),
            "HS-SH-B_BPFO": ("bearing_defect_envelope_rule", None),
            "IMS-SH-A_BPFI": ("bearing_defect_envelope_rule", None),
            "rms": ("high_speed_scuffing_rule", None),  # Generic baseline for RMS
        }
        if metric not in metric_to_rule:
            return None

        rule_id, override_lines = metric_to_rule[metric]
        chain = self.get_reasoning_chain(rule_id)
        if chain and "source_citations" in chain:
            citations = chain.get("source_citations", [])
            if citations:
                result = dict(citations[0])  # Return first (primary) citation as copy
                if override_lines:
                    result["line_start"], result["line_end"] = override_lines
                return result
        return None

    def knowledge_graph_nodes(self, *, node_type: str | None = None) -> list[dict[str, Any]]:
        nodes = self.raw("knowledge_graph.json").get("nodes", [])
        if node_type is None:
            return list(nodes)
        return [node for node in nodes if node.get("type") == node_type]

    def knowledge_graph_edges(self, *, rule_id: str | None = None) -> list[dict[str, Any]]:
        edges = self.raw("knowledge_graph.json").get("edges", [])
        if rule_id is None:
            return list(edges)
        return [edge for edge in edges if edge.get("rule_id") == rule_id]


def load_knowledge(knowledge_dir: Path | None = None) -> KnowledgeStore:
    """Convenience factory used by pipeline and tests."""
    return KnowledgeStore(knowledge_dir=knowledge_dir)

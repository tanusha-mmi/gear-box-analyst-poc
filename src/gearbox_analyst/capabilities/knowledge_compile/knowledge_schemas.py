"""Default and seed schemas for knowledge_graph.json and reasoning.json."""

from __future__ import annotations

from typing import Any


def empty_knowledge_graph() -> dict[str, Any]:
    return {
        "version": "1.0",
        "provenance": "LLM bootstrap or compile patches; nodes link components, sensors, metrics, and failure modes",
        "nodes": [],
        "edges": [],
    }


def empty_reasoning() -> dict[str, Any]:
    return {
        "version": "1.0",
        "provenance": "Reasoning chains keyed by hypothesis rule id; source_citations use document line numbers",
        "chains": {},
    }


def _node_id(kind: str, key: str) -> str:
    slug = key.lower().replace(" ", "_").replace("-", "_")
    return f"{kind}_{slug}"


def seed_knowledge_graph_from_rules(hypothesis_rules: dict[str, Any]) -> dict[str, Any]:
    """Build an initial knowledge graph from existing hypothesis rules."""
    graph = empty_knowledge_graph()
    graph["provenance"] = "Seeded from hypothesis_rules.json; extend via knowledge compile or bootstrap"
    nodes: dict[str, dict[str, Any]] = {}
    edges: list[dict[str, Any]] = []

    def add_node(node_id: str, node_type: str, label: str, **extra: Any) -> None:
        if node_id not in nodes:
            nodes[node_id] = {"id": node_id, "type": node_type, "label": label, **extra}

    for rule in hypothesis_rules.get("hypothesis_rules", []):
        rule_id = rule.get("id", "")
        component = rule.get("component", "")
        failure_modes = rule.get("failure_mode", [])
        if isinstance(failure_modes, str):
            failure_modes = [failure_modes]

        if component:
            comp_id = _node_id("component", component)
            add_node(comp_id, "component", component.replace("_", " ").title(), component_id=component)

        for mode in failure_modes:
            fm_id = _node_id("failure_mode", mode)
            add_node(fm_id, "failure_mode", mode.replace("_", " ").title(), failure_mode_id=mode)
            if component:
                edges.append(
                    {
                        "id": f"edge_{rule_id}_{mode}_affects",
                        "from": fm_id,
                        "to": comp_id,
                        "relation": "affects",
                        "rule_id": rule_id,
                    }
                )

        pattern = rule.get("evidence_pattern", {})
        for sensor_id in pattern.get("sensors", []):
            sensor_node = _node_id("sensor", sensor_id)
            add_node(sensor_node, "sensor", sensor_id, sensor_id=sensor_id)
            for mode in failure_modes:
                fm_id = _node_id("failure_mode", mode)
                edges.append(
                    {
                        "id": f"edge_{rule_id}_{sensor_id}_monitors",
                        "from": sensor_node,
                        "to": fm_id,
                        "relation": "monitors",
                        "rule_id": rule_id,
                    }
                )

        for condition in pattern.get("conditions", []):
            if not isinstance(condition, dict):
                continue
            metric = condition.get("metric", "")
            if not metric:
                continue
            metric_node = _node_id("metric", metric)
            add_node(metric_node, "metric", metric, metric_key=metric)
            for mode in failure_modes:
                fm_id = _node_id("failure_mode", mode)
                edges.append(
                    {
                        "id": f"edge_{rule_id}_{metric}_indicates",
                        "from": metric_node,
                        "to": fm_id,
                        "relation": "indicates",
                        "rule_id": rule_id,
                    }
                )

        for source_id in rule.get("source_ids", []):
            src_node = _node_id("source", source_id)
            add_node(src_node, "source", source_id, source_id=source_id)
            if rule_id:
                edges.append(
                    {
                        "id": f"edge_{rule_id}_{source_id}_supports",
                        "from": src_node,
                        "to": _node_id("failure_mode", failure_modes[0]) if failure_modes else src_node,
                        "relation": "supports",
                        "rule_id": rule_id,
                    }
                )

    graph["nodes"] = list(nodes.values())
    graph["edges"] = edges
    return graph


def seed_reasoning_from_rules(hypothesis_rules: dict[str, Any]) -> dict[str, Any]:
    """Build initial reasoning chains from hypothesis rules."""
    reasoning = empty_reasoning()
    reasoning["provenance"] = "Seeded from hypothesis_rules.json; line numbers added by knowledge compile"

    for rule in hypothesis_rules.get("hypothesis_rules", []):
        rule_id = rule.get("id")
        if not rule_id:
            continue

        failure_modes = rule.get("failure_mode", [])
        if isinstance(failure_modes, str):
            failure_modes = [failure_modes]
        failure_label = ", ".join(m.replace("_", " ") for m in failure_modes) or "unknown failure"
        component = rule.get("component", "gearbox").replace("_", " ")

        pattern = rule.get("evidence_pattern", {})
        sensors = ", ".join(pattern.get("sensors", [])) or "relevant sensors"
        conditions = [
            c.get("metric", str(c))
            for c in pattern.get("conditions", [])
            if isinstance(c, dict)
        ]
        condition_text = "; ".join(conditions) if conditions else "configured evidence pattern"

        summary = (
            f"If {condition_text} on {sensors}, conclude {failure_label} "
            f"on {component} (rule `{rule_id}`)."
        )
        if rule.get("disambiguation"):
            summary += f" {rule['disambiguation']}"
        elif rule.get("note"):
            summary += f" {rule['note']}"

        steps = [
            {
                "kind": "observation",
                "text": f"Collect vibration evidence from {sensors} using analyses: "
                f"{', '.join(pattern.get('analyses', [])) or 'screening and deep-dive tools'}.",
            },
            {
                "kind": "condition_check",
                "text": f"Verify rule conditions: {condition_text}.",
            },
            {
                "kind": "inference",
                "text": f"When required conditions match, rank {failure_label} on {component} "
                f"at confidence `{rule.get('confidence_if_matched', 'medium')}`.",
            },
        ]

        source_citations = [
            {
                "source_id": sid,
                "document": None,
                "line_start": None,
                "line_end": None,
                "excerpt": None,
            }
            for sid in rule.get("source_ids", [])
        ]

        reasoning["chains"][rule_id] = {
            "summary": summary,
            "steps": steps,
            "source_citations": source_citations,
        }

    return reasoning


def knowledge_graph_is_empty(graph: dict[str, Any]) -> bool:
    return not graph.get("nodes")

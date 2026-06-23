# Knowledge Requirements

Engineering knowledge required for gearbox vibration analysis, **as implemented** in `knowledge/active/*.json`. Investigations load these files at runtime via `KnowledgeStore`; the agent queries them through the `query_knowledge` tool.

---

## Sensor knowledge

**Implemented in:** `sensor_locations.json`, `component_registry.json`, `gearbox_structure.json`

| Requirement | JSON field / file |
|-------------|-------------------|
| Sensor name (AN3–AN10) | `sensor_locations.json` → `sensors[].sensor_id` |
| Sensor location on gearbox | `mount_description`, `figure_reference` |
| Component monitored | `monitored_component_id` → `component_registry.json` |
| Stage association | `gearbox_stage` (planetary, intermediate, high_speed) |

**Example (as stored):**

```
AN7 → HS-SH radial → high_speed_stage → HS-SH (High-Speed Shaft)
```

**Visual reference:** `docs/assets/nrel_grc_sensors/` (NREL Figure 5 diagram used in reports).

---

## Gearbox knowledge

**Implemented in:** `gearbox_kinematics.json`, `gearbox_structure.json`, `frequency_reference.json`

| Requirement | JSON field / file |
|-------------|-------------------|
| Gear stages | `gearbox_structure.json` → stages (planetary, intermediate, high_speed) |
| Gear ratios | `gearbox_kinematics.json` → `gear_ratios` |
| Gear tooth counts | `gearbox_kinematics.json` → `tooth_counts` |
| Shaft relationships | `gearbox_structure.json` + `knowledge_graph.json` |
| Gear mesh frequencies (GMF) | `frequency_reference.json` → per-stage Hz at nominal RPM |

**Queried at runtime:** `query_knowledge` with `gmf_for_sensor`, `sensor_stage`.

---

## Failure knowledge

**Implemented in:** `gear_failures.json`, `gearbox_damage_history.json`, `hypothesis_rules.json`, `reasoning.json`

For each failure mode the system stores:

| Requirement | JSON location |
|-------------|---------------|
| Name | `gear_failures.json` → `failure_modes[].name` |
| Description | `description`, `component_ids` |
| Causes | `typical_causes` |
| Symptoms / progression | `symptoms`, `progression` |
| Expected vibration indicators | `vibration_indicators` (metrics, sensors, thresholds) |
| Recommended actions | `recommended_actions` |
| NREL teardown mapping | `gearbox_damage_history.json` → damage locations per D1–D10 |
| Scoring rules | `hypothesis_rules.json` → evidence pattern → failure mode |
| Narrative reasoning | `reasoning.json` → chains linked to failure mode IDs |

**Examples in corpus:** Scuffing, Fretting Corrosion, Polishing Wear, Surface Fatigue, Bearing Overheating, Bearing Damage.

**Queried at runtime:** `query_knowledge` with `failure_mode`, `damage_guidance`.

---

## Bearing knowledge

**Implemented in:** `bearing_catalog.json`, `frequency_reference.json`

| Requirement | JSON location |
|-------------|-------------------|
| Bearing model per location | `bearing_catalog.json` |
| Defect frequencies (BPFO, BPFI, BSF, FTF) | `frequency_reference.json` → `bearing_defect_frequencies` |

**Queried at runtime:** `query_knowledge` with `bearings_for_sensor`; analysis via `bearing_frequencies` and `envelope_analysis` tools.

---

## Analysis tool catalog

**Implemented in:** `analysis_tool_catalog.json`

Maps screening flags and sensor types to analysis tools (FFT, envelope, GMF, SER, band energy). Used by:

- Deterministic `build_analysis_plan()` / `execute_analysis_plan()`
- Agent `run_analysis` tool
- Heuristic planner priority list

---

## Baseline knowledge

**Implemented in:** `baselines.json` (built, not compiled)

| Requirement | How populated |
|-------------|---------------|
| Healthy signal statistics | `build-baselines` from `data/Healthy/H1–H10` |
| Per-sensor RMS means/std | `baselines.json` → `sensors[ANx].rms` |
| Alert / alarm multipliers | Screening uses 1.5× / 2.0× vs healthy mean |

```bash
py -m src build-baselines
```

**Not patchable** via `knowledge compile` — must be recomputed when healthy data or metrics change.

---

## Bibliography & provenance

**Implemented in:** `sources_bibliography.json`

Each hypothesis rule and failure mode can reference `source_ids` (NREL papers, ISO standards, etc.). Reports include a **Knowledge provenance** section with active version and cited sources.

---

## Graph & reasoning (v5+)

**Implemented in:** `knowledge_graph.json`, `reasoning.json`

- **Knowledge graph** — entities (components, sensors, failure modes) and relationships
- **Reasoning** — structured explanation chains attached to hypotheses in reports

Seeded via `knowledge compile --bootstrap-graph` or incremental compile patches.

---

## Validation

Cross-reference integrity across all 15 files:

```bash
py knowledge/_validate_consistency.py
```

Run automatically on `knowledge publish` and `knowledge golden restore`.

---

## Related docs

- [KNOWLEDGE_VERSIONING.md](architecture/KNOWLEDGE_VERSIONING.md) — how JSON is updated
- [research/README.md](research/README.md) — adding new source documents
- [END_TO_END_GUIDE.md](END_TO_END_GUIDE.md) — where knowledge fits in the investigation flow

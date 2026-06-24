# Agentic AI Vibration Analyst — Architecture

Wind-turbine gearbox vibration analyst driven by an **investigation loop**, not a fixed pipeline.

---

## Principles

1. **Agent decides, tools measure** — The orchestrator chooses what to run next; DSP/physics code never diagnoses on its own.
2. **Evidence-first** — Every claim in a report must cite structured evidence IDs (`E001`, `E002`, …).
3. **Knowledge is queried, not hallucinated** — Frequencies, failure modes, and thresholds come from `knowledge/active/*.json` via tools.
4. **Guardrails are code** — Policy layer validates tool calls and step budget before execution.
5. **Auditable** — Full action log per case, persisted to `case_store/`; optional structured trace logs.
6. **Works offline** — Heuristic planner runs without an API key; LLM planner optional (gated).

---

## System diagram

```
┌──────────────────────────────────────────────────────────────────┐
│  CLI (py -m src.gearbox_analyst)                                  │
│  investigate · investigate-batch · eval · planner-gate · cases    │
│  knowledge · tools                                                │
└────────────────────────────┬─────────────────────────────────────┘
                             │
┌────────────────────────────▼─────────────────────────────────────┐
│  src/gearbox_analyst/agent/                                       │
│  InvestigationOrchestrator                                      │
│    Planner (Heuristic | LLM*) → Policy → ToolRegistry.execute   │
│  * LLM requires reports/planner_gate.json pass (or FORCE_LLM)   │
└────────────────────────────┬─────────────────────────────────────┘
                             │ ToolCall
┌────────────────────────────▼─────────────────────────────────────┐
│  src/gearbox_analyst/tools/                                       │
│  load_recording · screen_recording · run_analysis · query_knowledge│
│  collect_evidence · evaluate_hypotheses · compare_trend · …        │
└────────────────────────────┬─────────────────────────────────────┘
                             │
┌────────────────────────────▼─────────────────────────────────────┐
│  Capabilities + infrastructure                                    │
│  signal_processing · screening · diagnostics · reasoning · trend │
│  reports · evaluation · knowledge_compile                        │
│  loaders · persistence · llm (client + narrator) · trace         │
│  knowledge/active/*.json · docs/research/ (RAG for narrator)      │
└──────────────────────────────────────────────────────────────────┘
```

---

## Investigation loop

```
INIT case from recording path(s)
REPEAT until STOP:
  1. Planner reads CaseState summary → proposes ToolCall
  2. Policy validates call (allowlist, params, budget)
  3. Registry executes tool → ToolResult (+ optional trace log)
  4. CaseState updated (screening, analyses, evidence, hypotheses, trend, action log)
  5. Check STOP: conclusive score | max steps | policy block | planner done
SYNTHESIZE report (optional LLM narrator, sensor map PNG)
PERSIST case to case_store/{case_id}.json
```

### Stop conditions

| Condition | Behavior |
|-----------|----------|
| Top hypothesis score ≥ 0.75 and 2× runner-up | Conclude early |
| `max_steps` reached (default 22) | Force evidence + hypotheses if missing, then conclude |
| Policy blocks further useful tools | Conclude |
| Planner returns no further action | Conclude |
| Tool execution failure | `status == failed` |

---

## Package layout

```
src/gearbox_analyst/
  agent/              Orchestrator, Policy, Planner (heuristic + LLM)
  tools/              Registry, schemas, implementations
  domain/             CaseState, models, constants, serialization
  capabilities/
    signal_processing/  RMS, FFT, envelope, GMF, bearing physics
    screening/          RMS vs baselines
    diagnostics/        Analysis plan from screening flags
    reasoning/          Evidence collection, hypothesis scoring
    reports/            Agentic + deterministic markdown, sensor diagram
    evaluation/         Benchmark harness, planner gate
    trend/              Multi-recording RMS drift (D1–D10)
    knowledge_compile/  LLM extract, publish, rollback
  infrastructure/     loaders, persistence, llm, observability, env
  interfaces/cli/     app.py (router), agentic.py, deterministic.py, knowledge.py
```

---

## Tool catalog

| Tool | Description |
|------|-------------|
| `load_recording` | Load `.mat` → `SignalBundle` (AN3–AN10, HSS RPM, condition) |
| `screen_recording` | RMS screening vs `baselines.json` (alert 1.5×, alarm 2.0×) |
| `run_analysis` | One analysis tool on one sensor (from `analysis_tool_catalog.json`) |
| `query_knowledge` | GMF, bearings, failure modes, damage history, tool catalog, sensor stage |
| `collect_evidence` | Merge screening + analysis → numbered evidence IDs |
| `evaluate_hypotheses` | Score rules from `hypothesis_rules.json` |
| `list_available_analyses` | Valid analysis tools for a sensor |
| `compare_trend` | Multi-recording RMS drift across sibling files (e.g. D1–D10) |

### Analysis tools (via `run_analysis`)

`rms`, `kurtosis`, `fft`, `band_energy`, `gear_mesh_frequency`, `sideband_analysis`, `envelope_analysis`, `bearing_frequencies`, `shaft_frequency`

---

## Planner modes

### Heuristic (default)

1. **Load + screen** — always first
2. **Priority deep-dives** on alarm sensors (`ALARM_PRIORITY`: AN9 envelope, AN7 sideband/SER, planetary GMF, etc.)
3. **IMS ambiguity** — when AN6 appears normal on damaged recordings: `compare_trend`, `query_knowledge(damage_guidance)`, AN6 `band_energy`
4. **Synthesize** — `collect_evidence` → `evaluate_hypotheses`
5. **Weak score** (< 0.55) — supplementary GMF/bearing checks, re-collect evidence

### LLM (optional, gated)

Set `OLLAMA_API_KEY` in `.env`, run `planner-gate`, then `--planner llm`. OpenAI-style function-calling against `TOOL_DEFINITIONS`. Policy still enforces allowlist. Falls back to heuristic if gate not passed (unless `ANALYST_FORCE_LLM=1`).

---

## Report output

Agentic reports (`write_investigation_report`) include:

| Section | Source |
|---------|--------|
| Executive summary | Template or LLM (`--narrate`, optional `--rag`) |
| Sensor map PNG | `sensor_diagram.py` — yellow alert / red alarm on NREL Figure 5 |
| Screening table | RMS vs baseline per sensor |
| Trend analysis | `compare_trend` results when run |
| Key evidence | Numbered evidence with status |
| Ranked hypotheses | Score, evidence IDs, failure knowledge enrichment |
| Knowledge provenance | Active version, source IDs on rules |
| Investigation trace | Every planner step and tool result |

---

## Narration & provenance

| Feature | Flag / config |
|---------|----------------|
| LLM executive summary | `--narrate` |
| Research RAG context | `--narrate --rag` |
| Bibliography on rules | `sources_bibliography.json` + `source_ids` on rules |
| Structured trace logs | `--trace` or `ANALYST_TRACE=1` |
| Versioned knowledge | `knowledge compile` → review → `publish` — see [KNOWLEDGE_VERSIONING.md](KNOWLEDGE_VERSIONING.md) |

---

## Deterministic vs agentic

| Deterministic (`analyze`) | Agentic (`investigate`) |
|---------------------------|-------------------------|
| Fixed pipeline plan | Planner chooses each step |
| `*_analysis_report_*.md` | `*_agentic_report_*.md` + action trace + sensor map |
| Same baselines and knowledge | Same engines, different orchestration |
| No case_store | Persists `case_store/{uuid}.json` |

---

## Evaluation

| Command | Purpose |
|---------|---------|
| `eval` | Score D1–D10 failure-mode hits + H1–H10 healthy sanity |
| `planner-gate` | Compare heuristic vs LLM on full benchmark; writes `reports/planner_gate.json` |

Behavior tests in `tests/test_golden_investigations.py` lock expected behavior for D1, D2, H1.

---

## CLI reference

```bash
# Install + baselines
py -m pip install -e ".[dev]"
py -m src build-baselines

# Single investigation
py -m src.gearbox_analyst investigate data/Damaged/D1.mat
py -m src.gearbox_analyst investigate data/Damaged/D1.mat --narrate --trace

# Batch (default: data/Damaged, no case_store unless --persist-cases)
py -m src.gearbox_analyst investigate-batch

# Knowledge versioning
py -m src.gearbox_analyst knowledge status
py -m src.gearbox_analyst knowledge compile
py -m src.gearbox_analyst knowledge publish --proposal {id}
py -m src.gearbox_analyst knowledge rollback --version v5

# Benchmark + LLM planner gate
py -m src.gearbox_analyst eval
py -m src.gearbox_analyst planner-gate

# Deterministic one-shot
py -m src analyze data/Damaged/D1.mat

# Dev verification
py -m src dev scaffold-check
py -m src dev reasoning-test data/Damaged/D1.mat

# Tests
pytest
```

---

## Related docs

- [END_TO_END_GUIDE.md](../END_TO_END_GUIDE.md) — visual walkthrough
- [CLI_REFERENCE.md](../CLI_REFERENCE.md) — full command reference
- [SYSTEM_DESIGN.md](SYSTEM_DESIGN.md) — goals and component map

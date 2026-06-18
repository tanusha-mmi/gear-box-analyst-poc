# Agentic AI Vibration Analyst — Architecture

Wind-turbine gearbox vibration analyst driven by an **investigation loop**, not a fixed pipeline.

---

## Principles

1. **Agent decides, tools measure** — The orchestrator chooses what to run next; DSP/physics code never diagnoses on its own.
2. **Evidence-first** — Every claim in a report must cite structured evidence IDs.
3. **Knowledge is queried, not hallucinated** — Frequencies, failure modes, and thresholds come from `knowledge/*.json` via tools.
4. **Guardrails are code** — Policy layer validates tool calls and report claims before they reach the user.
5. **Auditable** — Full action log per case, persisted to `case_store/`; optional structured trace logs.
6. **Works offline** — Heuristic planner runs without an API key; LLM planner optional (gated).

---

## System diagram

```
┌──────────────────────────────────────────────────────────────────┐
│  CLI (py -m src.gearbox_analyst)                                  │
│  investigate · investigate-batch · eval · planner-gate · cases    │
└────────────────────────────┬─────────────────────────────────────┘
                             │
┌────────────────────────────▼─────────────────────────────────────┐
│  src/gearbox_analyst/agent/                                       │
│  Orchestrator ──► Planner (Heuristic | LLM*) ──► Policy          │
│  * LLM requires reports/planner_gate.json pass                    │
└────────────────────────────┬─────────────────────────────────────┘
                             │ ToolCall
┌────────────────────────────▼─────────────────────────────────────┐
│  src/gearbox_analyst/tools/                                       │
│  load_recording · screen_recording · run_analysis · query_knowledge │
│  collect_evidence · evaluate_hypotheses · compare_trend · …        │
└────────────────────────────┬─────────────────────────────────────┘
                             │
┌────────────────────────────▼─────────────────────────────────────┐
│  Capabilities + infrastructure                                    │
│  signal_processing · screening · reasoning · reports · evaluation  │
│  loaders · persistence · llm (narrator) · observability (trace)   │
│  knowledge/*.json · docs/research/ (RAG for narrator only)        │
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
  4. CaseState updated (evidence, hypotheses, trend, action log)
  5. Check STOP: conclusive | max steps | policy block
SYNTHESIZE report (optional LLM narrator)
PERSIST case to case_store/{case_id}.json
```

### Stop conditions

| Condition | Behavior |
|-----------|----------|
| Top hypothesis score ≥ 0.75 and 2× runner-up | Conclude |
| `max_steps` reached (default 22) | Conclude with forced synthesis if needed |
| Policy blocks further useful tools | Conclude |
| `status == escalated` | Await human |

---

## Package layout

```
src/gearbox_analyst/
  agent/              Orchestrator, Policy, Planner
  tools/              Registry, schemas, implementations
  domain/             CaseState, models, constants
  capabilities/       screening, diagnostics, reasoning, reports, evaluation, trend
  infrastructure/     loaders, persistence, llm, observability, env
  interfaces/cli/     app.py (router), agentic.py, deterministic.py
```

---

## Tool catalog

| Tool | Description |
|------|-------------|
| `load_recording` | Load .mat → SignalBundle |
| `screen_recording` | RMS screening vs baselines |
| `run_analysis` | One analysis tool on one sensor |
| `query_knowledge` | GMF, bearings, failure modes, damage history |
| `collect_evidence` | Merge screening + analysis → evidence IDs |
| `evaluate_hypotheses` | Score rules from hypothesis_rules.json |
| `list_available_analyses` | Tools valid for a sensor |
| `compare_trend` | Multi-recording RMS drift across siblings (D1–D10) |

---

## Planner modes

### Heuristic (default)

1. Load + screen
2. Priority deep-dives on alarm sensors (bearing envelope, HSS SER, planetary GMF)
3. IMS ambiguous (AN6 normal on damaged) → `compare_trend` → band energy
4. `collect_evidence` → `evaluate_hypotheses`
5. Weak score → supplementary analyses

### LLM (optional, gated)

Set `OLLAMA_API_KEY` in `.env`, run `planner-gate`, then `--planner llm`. Function-calling against the same tool registry. Policy still enforces allowlist. Falls back to heuristic if gate not passed (unless `ANALYST_FORCE_LLM=1`).

---

## Narration & provenance

| Feature | Flag / config |
|---------|----------------|
| LLM executive summary | `--narrate` |
| Research RAG context | `--narrate --rag` |
| Bibliography on rules | `knowledge/active/sources_bibliography.json` + `source_ids` on rules |
| Structured trace logs | `--trace` or `ANALYST_TRACE=1` |
| Versioned knowledge | `knowledge compile` → review → `knowledge publish` — see [KNOWLEDGE_VERSIONING.md](KNOWLEDGE_VERSIONING.md) |

---

## CLI reference

```bash
# Install
py -m pip install -e ".[dev]"

# Single investigation
py -m src.gearbox_analyst investigate data/Damaged/D1.mat
py -m src.gearbox_analyst investigate data/Damaged/D1.mat --narrate --trace

# Batch (default: data/Damaged, no case_store unless --persist-cases)
py -m src.gearbox_analyst investigate-batch

# Knowledge versioning
py -m src.gearbox_analyst knowledge status
py -m src.gearbox_analyst knowledge compile
py -m src.gearbox_analyst knowledge publish --proposal {id}

# Benchmark + LLM planner gate
py -m src.gearbox_analyst eval
py -m src.gearbox_analyst planner-gate

# Deterministic Phase-1 pipeline (production-style one-shot)
py -m src analyze data/Damaged/D1.mat
py -m src build-baselines

# Dev verification (moved under dev subcommand)
py -m src dev scaffold-check
py -m src dev load-test

# Tests
pytest
```

---

## Deterministic vs agentic

| Deterministic (`analyze`) | Agentic (`investigate`) |
|---------------------------|-------------------------|
| Fixed pipeline plan | Planner chooses each step |
| Phase-1 report | Agentic report + action trace |
| `build-baselines` | Same baselines used by agent tools |

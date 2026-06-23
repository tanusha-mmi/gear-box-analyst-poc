# Gearbox Analyst POC — System Design

## Goal

Build an **agentic AI vibration analyst** that mimics the workflow of a wind-turbine gearbox vibration analyst on the NREL GRC benchmark dataset.

The system should:

1. Load gearbox vibration signals from `.mat` files
2. Screen multiple sensors against healthy baselines
3. Run targeted physics-informed analyses (FFT, envelope, GMF, bearing peaks, SER)
4. Map abnormal signals to gearbox components using structured knowledge
5. Generate ranked failure hypotheses with evidence IDs
6. Produce an explainable analyst-style markdown report (optional sensor map, LLM narrative)

---

## Benchmark context

| Item | Detail |
|------|--------|
| Dataset | NREL Gearbox Reliability Collaborative (GRC) dynamometer recordings |
| Healthy | `H1.mat` – `H10.mat` in `data/Healthy/` |
| Damaged | `D1.mat` – `D10.mat` in `data/Damaged/` (progressive damage) |
| Sensors | AN3–AN10 accelerometers |
| Sample rate | 40 kHz, 60 s per file |
| Nominal HSS RPM | 1,800 |

---

## High-level architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│  CLI (interfaces/cli/app.py)                                            │
│  investigate · eval · knowledge · analyze · build-baselines · dev       │
└───────────────────────────────┬─────────────────────────────────────────┘
                                │
         ┌──────────────────────┼──────────────────────┐
         │                      │                      │
         ▼                      ▼                      ▼
┌─────────────────┐  ┌─────────────────┐  ┌─────────────────────────┐
│ Agentic path    │  │ Deterministic   │  │ Knowledge compile       │
│ Orchestrator    │  │ run_pipeline()  │  │ compile → publish       │
│ Planner+Policy  │  │ (fixed order)   │  │ (manual, gated)         │
└────────┬────────┘  └────────┬────────┘  └────────────┬────────────┘
         │                    │                        │
         └────────────────────┼────────────────────────┘
                              ▼
┌─────────────────────────────────────────────────────────────────────────┐
│  Tool registry + capabilities                                           │
│  screening · diagnostics · signal_processing · reasoning · trend        │
│  reports · evaluation · knowledge_compile                                 │
└───────────────────────────────┬─────────────────────────────────────────┘
                                │
         ┌──────────────────────┼──────────────────────┐
         ▼                      ▼                      ▼
┌─────────────────┐  ┌─────────────────┐  ┌─────────────────────────┐
│ knowledge/active│  │ data/*.mat      │  │ docs/research/          │
│ 15 JSON files   │  │ H1–H10, D1–D10  │  │ inbox → integrated      │
└─────────────────┘  └─────────────────┘  └─────────────────────────┘
```

---

## Data flow (agentic — primary path)

```
.mat recording
    → load_recording        SignalBundle (8 channels, RPM, condition)
    → screen_recording      alarm/alert per sensor vs baselines.json
    → run_analysis (×N)     FFT, band_energy, envelope, GMF, SER, bearing peaks
    → compare_trend (opt.)  RMS drift across sibling D1–D10 files
    → query_knowledge (opt.) GMF, bearings, failure modes, damage history
    → collect_evidence      numbered evidence IDs (E001, E002, …)
    → evaluate_hypotheses   ranked failure modes from hypothesis_rules.json
    → report + case_store   markdown + JSON audit trail
```

---

## Component responsibilities

| Layer | Package | Responsibility |
|-------|---------|----------------|
| **Agent** | `agent/` | Investigation loop, planner (heuristic/LLM), policy guardrails |
| **Tools** | `tools/` | Stable tool API the planner calls; dispatches to capabilities |
| **Domain** | `domain/` | `CaseState`, `SignalBundle`, `Evidence`, `Hypothesis` |
| **Capabilities** | `capabilities/` | Deterministic engines (DSP, screening, reasoning, reports, eval) |
| **Infrastructure** | `infrastructure/` | Loaders, LLM client/narrator, case persistence, trace logs |
| **Interfaces** | `interfaces/cli/` | Command routing: agentic, deterministic, knowledge |

---

## Knowledge model

Runtime engineering knowledge lives in `knowledge/active/` as **15 JSON files** (see [KNOWLEDGE_REQUIREMENTS.md](../KNOWLEDGE_REQUIREMENTS.md)). Investigations **query** this knowledge via `query_knowledge` — they never mutate it.

Updates follow a manual pipeline: `docs/research/inbox/` → `knowledge compile` → human review → `knowledge publish`. See [KNOWLEDGE_VERSIONING.md](KNOWLEDGE_VERSIONING.md).

`baselines.json` is built separately via `build-baselines` from healthy recordings.

---

## Output artifacts

### Agentic report (`investigate`)

- Executive summary (template or LLM with `--narrate`)
- Annotated sensor location diagram (`{stem}_sensor_map_{timestamp}.png`)
- Screening table, trend summary, ranked hypotheses with evidence
- Investigation trace (every tool call)
- Knowledge provenance and disambiguation notes

### Case store (`case_store/{uuid}.json`)

Full audit trail: actions, screening, analyses, evidence, hypotheses, planner mode, knowledge version.

### Evaluation (`eval`)

Scorecard JSON comparing top hypothesis vs NREL ground truth for D1–D10 and healthy sanity on H1–H10.

---

## Implementation phases (as built)

| Phase | Status | What shipped |
|-------|--------|--------------|
| **1 — Deterministic pipeline** | Done | `analyze`, screening, analysis plan, evidence, hypotheses |
| **2 — Agentic loop** | Done | Orchestrator, heuristic planner, policy, tool registry, reports |
| **3 — LLM assistance** | Optional | LLM planner (gated), narrator (`--narrate`), RAG (`--rag`) |
| **4 — Knowledge versioning** | Done | Compile, publish, rollback, golden kit |
| **5 — Evaluation harness** | Done | `eval`, `planner-gate`, golden investigation tests |

---

## Design principles

1. **Agent decides, tools measure** — DSP code returns metrics; diagnosis is evidence + rules + planner choices.
2. **Evidence-first** — Every claim cites structured evidence IDs.
3. **Knowledge is queried, not hallucinated** — Frequencies and failure modes come from JSON.
4. **Guardrails are code** — Policy validates tool calls, step budget, and early-stop rules.
5. **Auditable** — Full action log per case; optional structured trace (`--trace`).
6. **Works offline** — Heuristic planner needs no API key.

---

## Related docs

- [END_TO_END_GUIDE.md](../END_TO_END_GUIDE.md) — pictorial walkthrough
- [AGENTIC.md](AGENTIC.md) — investigation loop detail
- [FOLDER_STRUCTURE.md](FOLDER_STRUCTURE.md) — repository layout
- [CLI_REFERENCE.md](../CLI_REFERENCE.md) — commands

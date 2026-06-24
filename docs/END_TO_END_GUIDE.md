# End-to-End Guide — Gearbox Agentic Vibration Analyst POC

A pictorial walkthrough of what this proof-of-concept does from first setup through investigation, knowledge updates, and benchmark evaluation.

**Audience:** engineers, reviewers, and new contributors who want to see the full system at a glance.

**Companion docs:** [CLI_REFERENCE.md](CLI_REFERENCE.md) · [AGENTIC.md](architecture/AGENTIC.md) · [SYSTEM_DESIGN.md](architecture/SYSTEM_DESIGN.md)

---

## 1. What this POC does (one picture)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         GEARBOX ANALYST POC                                  │
│                                                                              │
│   NREL GRC .mat recordings          Versioned engineering knowledge          │
│   (H1–H10 healthy, D1–D10 damaged)  (15 JSON files in knowledge/active/)    │
│              │                                    │                          │
│              └──────────────┬─────────────────────┘                          │
│                             ▼                                                │
│                    ┌─────────────────┐                                       │
│                    │  INVESTIGATION  │  Planner chooses tools step-by-step   │
│                    │     AGENT       │  Policy enforces guardrails          │
│                    └────────┬────────┘                                       │
│                             │                                                │
│         ┌───────────────────┼───────────────────┐                            │
│         ▼                   ▼                   ▼                            │
│   Screen & analyze    Collect evidence    Rank hypotheses                    │
│   (physics DSP)       (E001, E002, …)     (scuffing, bearing, …)             │
│                             │                                                │
│                             ▼                                                │
│              ┌──────────────────────────────┐                                │
│              │  ANALYST REPORT (.md + PNG)   │                               │
│              │  + case_store audit JSON      │                               │
│              └──────────────────────────────┘                                │
└─────────────────────────────────────────────────────────────────────────────┘
```

**In plain language:** load a vibration recording, compare it to how healthy gears sounded, run targeted spectral analyses, match patterns to known failure modes from engineering documents, and write a report a human analyst could review — with every step logged.

---

## 2. The benchmark data

### 2.1 Recording layout

```
data/
├── Healthy/          ← baseline population
│   H1.mat … H10.mat
└── Damaged/          ← progressive damage (teardown-documented)
    D1.mat … D10.mat
```

### 2.2 What's inside each `.mat` file

```
┌─────────────────────────────────────────────────────────┐
│  SignalBundle (60 seconds @ 40 kHz)                      │
├─────────────────────────────────────────────────────────┤
│  AN3  – ring gear radial (6 o'clock)                     │
│  AN4  – ring gear radial (12 o'clock)                    │
│  AN5  – low-speed shaft radial                           │
│  AN6  – intermediate shaft radial  ← IMS weak signatures│
│  AN7  – high-speed shaft radial    ← scuffing / GMF     │
│  AN8  – HSS upwind bearing radial                        │
│  AN9  – HSS downwind bearing radial ← envelope / BPFI   │
│  AN10 – (see NREL Figure 6)                              │
│  HSS RPM, torque, generator speed metadata               │
└─────────────────────────────────────────────────────────┘
```

### 2.3 Sensor map (physical context)

Reports embed an annotated NREL Figure 5 diagram. Assets live in `docs/assets/nrel_grc_sensors/`.

```
                    [ Wind turbine gearbox — schematic ]
                              ┌─────┐
                         AN4  │     │  AN3
                    (12 o'clock)     (6 o'clock ring)
                              │ LS  │
                         AN5 ─┤     ├─ AN6 (IMS)
                              │ HS  │
                         AN7 ─┤     ├─ AN8 / AN9 / AN10
                              └─────┘

    Report overlay:  GREY = normal   YELLOW = alert   RED = alarm
                     (grey mount regions only, not full image)
```

See [assets/nrel_grc_sensors/README.md](assets/nrel_grc_sensors/README.md) for extraction and calibration scripts.

---

## 3. Prerequisites (before first investigation)

```mermaid
flowchart LR
    A[Clone repo] --> B[pip install -e .]
    B --> C[copy .env.example]
    C --> D[build-baselines]
    D --> E[knowledge/active ready]
    E --> F[investigate D1.mat]

    subgraph knowledge [Knowledge layer]
        E
        K1[15 JSON files]
        K2[baselines.json from H1-H10]
    end
```

| Step | Command | Result |
|------|---------|--------|
| Install | `py -m pip install -e ".[dev]"` | Package `gearbox-analyst` + pytest |
| Env (optional LLM) | `copy .env.example .env` | API keys for planner/narrator/compile |
| Healthy baselines | `py -m src build-baselines` | `knowledge/active/baselines.json` |
| Verify layout | `py -m src dev scaffold-check` | Folders and knowledge present |
| Rebuild from sources | `py -m src.gearbox_analyst knowledge reset-for-compile --yes` | Prepare clean knowledge for compile |

**Without baselines**, `screen_recording` raises an error — screening cannot compare damaged RMS to healthy norms.

---

## 4. Two investigation modes

```
                    ┌─────────────────────────────────────┐
                    │         Same engines underneath      │
                    │  screening · DSP · evidence · rules    │
                    └─────────────────┬───────────────────┘
                                      │
              ┌───────────────────────┴───────────────────────┐
              ▼                                               ▼
   ┌──────────────────────┐                    ┌──────────────────────────┐
   │  DETERMINISTIC        │                    │  AGENTIC (primary)        │
   │  py -m src analyze    │                    │  py -m src.gearbox_analyst │
   │                       │                    │       investigate         │
   │  Fixed script order   │                    │  Planner picks each step  │
   │  No action trace      │                    │  Full audit in case_store │
   │  analysis_report.md   │                    │  agentic_report.md + map  │
   └──────────────────────┘                    └──────────────────────────┘
```

| Aspect | `analyze` | `investigate` |
|--------|-----------|---------------|
| Orchestration | `run_pipeline()` fixed sequence | `InvestigationOrchestrator` loop |
| Planner | N/A (built-in plan) | Heuristic (default) or LLM |
| Step budget | All planned analyses | Default max 22 tool calls |
| Trend analysis | No | Yes (`compare_trend` on D-series) |
| Output trace | No | Yes — every tool call logged |
| Sensor map PNG | No | Yes |
| Case JSON | No | `case_store/{uuid}.json` |

---

## 5. Agentic investigation — full flow

### 5.1 Sequence diagram

```mermaid
sequenceDiagram
    participant User
    participant CLI
    participant Orch as Orchestrator
    participant Plan as Planner
    participant Pol as Policy
    participant Reg as ToolRegistry
    participant Cap as Capabilities
    participant Know as knowledge/active
    participant Rpt as Report

    User->>CLI: investigate D1.mat
    CLI->>Orch: investigate(recording)
    Orch->>Plan: resolve_planner(heuristic)

    loop Until concluded or max steps
        Plan->>Plan: read CaseState summary
        Plan-->>Orch: ToolCall
        Orch->>Pol: check_tool_call()
        alt blocked
            Pol-->>Orch: deny → conclude
        else allowed
            Orch->>Reg: execute(tool, case)
            Reg->>Cap: screen / analyze / evidence …
            Cap->>Know: query frequencies, rules
            Cap-->>Reg: ToolResult
            Reg-->>Orch: update CaseState
        end
    end

    Orch->>Rpt: write_investigation_report()
    Orch-->>CLI: CaseState
    CLI-->>User: reports/D1_agentic_report_*.md
```

### 5.2 Investigation loop (ASCII)

```
  START
    │
    ▼
┌───────────────┐     no      ┌────────────────────┐
│ load_recording│────────────►│ screen_recording    │
└───────────────┘             └─────────┬──────────┘
                                        │
                    ┌───────────────────┼───────────────────┐
                    ▼                   ▼                   ▼
            run_analysis          compare_trend      query_knowledge
            (FFT, envelope,       (D1–D10 RMS        (GMF, bearings,
             GMF, SER, …)          drift)             failure modes)
                    │                   │                   │
                    └───────────────────┼───────────────────┘
                                        ▼
                              ┌─────────────────┐
                              │ collect_evidence │──► E001, E002, …
                              └────────┬────────┘
                                       ▼
                              ┌──────────────────┐
                              │evaluate_hypotheses│──► ranked failure modes
                              └────────┬─────────┘
                                       │
                         score ≥ threshold? ──yes──► CONCLUDE
                                       │
                                      no
                                       │
                              more analyses? ──yes──► loop (≤ max_steps)
                                       │
                                      no
                                       ▼
                                    CONCLUDE
                                       │
                                       ▼
                              WRITE REPORT + SAVE CASE
```

### 5.3 Typical heuristic planner phases

| Phase | Tools | Purpose |
|-------|-------|---------|
| 1 — Triage | `load_recording`, `screen_recording` | Find alarm/alert sensors |
| 2 — Deep dive | `run_analysis` on AN9, AN7, AN3… | Envelope, SER, GMF per priority |
| 3 — IMS ambiguity | `compare_trend`, `query_knowledge`, AN6 analyses | AN6 often normal on single file |
| 4 — Synthesize | `collect_evidence`, `evaluate_hypotheses` | Score failure modes |
| 5 — Weak score | Extra GMF/bearing runs | Boost confidence if top < 0.55 |

---

## 6. Tool layer — what the agent can call

```
┌─────────────────────────────────────────────────────────────────┐
│                        ToolRegistry                              │
├─────────────────┬───────────────────────────────────────────────┤
│ Agent tools     │ Underlying capability                          │
├─────────────────┼───────────────────────────────────────────────┤
│ load_recording  │ infrastructure/loaders/signal.py               │
│ screen_recording│ capabilities/screening/screening.py            │
│ run_analysis    │ capabilities/diagnostics/execution.py          │
│ query_knowledge │ infrastructure/loaders/knowledge.py            │
│ collect_evidence│ capabilities/reasoning/evidence.py             │
│ evaluate_hypoth.│ capabilities/reasoning/hypotheses.py           │
│ compare_trend   │ capabilities/trend/compare.py                    │
│ list_available… │ analysis_tool_catalog.json                     │
└─────────────────┴───────────────────────────────────────────────┘
```

### Analysis tools (invoked via `run_analysis`)

```
Time domain          Frequency / physics
───────────          ───────────────────
rms                  fft
kurtosis             band_energy
                     gear_mesh_frequency
                     sideband_analysis (SER)
                     envelope_analysis
                     bearing_frequencies
                     shaft_frequency
```

---

## 7. Knowledge layer — how engineering facts enter the system

Knowledge is **versioned JSON**, not embedded in model weights.

```mermaid
flowchart TB
    subgraph sources [Research sources]
        IN[inbox/*.pdf .md]
        BD[base-documents/]
    end

    subgraph compile [Manual compile pipeline]
        C[knowledge compile]
        P[proposals/REVIEW.md]
        Pub[knowledge publish]
    end

    subgraph runtime [Runtime]
        A[knowledge/active/]
        V[versions/v1-v5/]
    end

    IN --> C
    BD --> C
    C --> P
    P -->|human approval| Pub
    Pub --> A
    Pub --> V
    A -->|query_knowledge tool| INV[Investigation agent]

    BL[build-baselines] -->|baselines.json only| A
```

### 15 JSON files at runtime

```
knowledge/active/
├── component_registry.json      ─┐
├── gearbox_structure.json        │
├── gearbox_kinematics.json       ├── physical + kinematic model
├── sensor_locations.json        ─┘
├── frequency_reference.json     ─── GMF, bearing defect Hz
├── bearing_catalog.json
├── gear_failures.json           ─── failure mode encyclopedia
├── gearbox_damage_history.json  ─── NREL teardown per D1–D10
├── analysis_tool_catalog.json   ─── which analysis for which flag
├── hypothesis_rules.json        ─── evidence → score
├── reasoning.json               ─── narrative chains
├── knowledge_graph.json         ─── entity relationships
├── sources_bibliography.json    ─── citations
├── data_loader_metadata.json
└── baselines.json               ─── from build-baselines (not compile)
```

Knowledge is rebuilt through `knowledge reset-for-compile` -> `knowledge compile` -> `knowledge publish`.

---

## 8. From evidence to hypotheses

```
  Screening                    Analysis results
  (alarm AN7, AN9)            (SER high, BPFI peak, GMF harmonic)
         │                              │
         └──────────┬───────────────────┘
                    ▼
           ┌─────────────────┐
           │ collect_evidence │
           └────────┬────────┘
                    ▼
    ┌───────────────────────────────────────┐
    │ Evidence bundle                        │
    │  E001  AN7 RMS alarm vs baseline       │
    │  E002  AN7 SER alert at HSS GMF       │
    │  E003  AN9 envelope BPFI alarm         │
    │  …                                     │
    └────────────────┬──────────────────────┘
                     ▼
           ┌─────────────────────┐
           │ evaluate_hypotheses  │◄── hypothesis_rules.json
           └────────┬────────────┘
                    ▼
    ┌───────────────────────────────────────┐
    │ Ranked hypotheses                      │
    │  1. Scuffing — HS-ST Gear Set  (0.82)  │
    │  2. Bearing Overheating — HS DW (0.61) │
    │  3. …                                  │
    └───────────────────────────────────────┘
```

Policy can **conclude early** when top score ≥ 0.75 and clearly ahead of runner-up.

---

## 9. Report output — what you get

### 9.1 File artifacts

```
reports/
├── D1_agentic_report_2026-06-23_10-18-38.md    ← main report
├── D1_sensor_map_2026-06-23_10-18-38.png         ← annotated diagram
└── eval_results.json                             ← after `eval`

case_store/
└── a1b2c3d4-....json                             ← full investigation JSON
```

### 9.2 Report sections (agentic)

| # | Section | Content |
|---|---------|---------|
| 1 | Title block | Recording, condition, knowledge version, planner mode |
| 2 | Executive summary | Template or LLM (`--narrate`) |
| 3 | Sensor locations | Embedded sensor map PNG |
| 4 | Sensor screening | RMS table vs healthy baseline |
| 5 | Trend analysis | Multi-file drift when `compare_trend` ran |
| 6 | Key evidence | Numbered facts with alert/alarm status |
| 7 | Failure hypotheses | Ranked modes, scores, linked evidence |
| 8 | Knowledge provenance | Version, source IDs |
| 9 | Diagnostic disambiguation | When rules overlap |
| 10 | Recommended actions | Consolidated from failure knowledge |
| 11 | Investigation trace | Every planner step (audit trail) |
| 12 | Open questions | Gaps or weak scores |

### 9.3 Optional LLM narration

```
--narrate          LLM writes executive summary (template fallback offline)
--narrate --rag    + excerpts from docs/research/*.md
```

Narration **does not** change hypotheses — it only prose-wraps deterministic results.

---

## 10. Evaluation & quality gates

### 10.1 Benchmark eval

```bash
py -m src.gearbox_analyst eval
```

```
For each recording in D1–D10, H1–H10:
    run investigate (heuristic)
    compare top hypothesis to NREL ground truth
    record pass/fail, evidence coverage

Write reports/eval_results.json
```

### 10.2 Planner gate (LLM safety)

```bash
py -m src.gearbox_analyst planner-gate
```

```
Run full benchmark with heuristic planner  ──┐
Run full benchmark with LLM planner        ──┼──► compare pass rates
                                            │
Write reports/planner_gate.json            ──┘
    approved: true/false/skipped

--planner llm only honored when approved (or ANALYST_FORCE_LLM=1)
```

### 10.3 Publish gate (knowledge safety)

On `knowledge publish`:

1. JSON consistency validator
2. `pytest tests/`
3. Eval regression vs `manifest.last_eval_pass_rate`

Failed publish **rolls back** `knowledge/active/`.

---

## 11. Complete system map

```mermaid
flowchart TB
    subgraph input [Inputs]
        MAT[data/*.mat]
        ENV[.env LLM keys]
    end

    subgraph cli [CLI router]
        APP[app.py]
        AG[agentic.py]
        DT[deterministic.py]
        KN[knowledge.py]
    end

    subgraph agent [Agent core]
        ORCH[Orchestrator]
        PL[Planner]
        PO[Policy]
        TR[ToolRegistry]
    end

    subgraph cap [Capabilities]
        SP[signal_processing]
        SC[screening]
        DG[diagnostics]
        RS[reasoning]
        RP[reports]
        EV[evaluation]
        KC[knowledge_compile]
    end

    subgraph infra [Infrastructure]
        LD[loaders]
        LLM[llm client + narrator]
        CS[case_store]
    end

    subgraph know [Knowledge]
        ACT[knowledge/active]
        VERS[knowledge/versions]
    end

    MAT --> APP
    ENV --> APP
    APP --> AG & DT & KN
    AG --> ORCH
    ORCH --> PL & PO
    PL --> TR
    PO --> TR
    TR --> cap
    cap --> LD
    LD --> ACT
    KN --> KC
    KC --> ACT
    ACT -.-> VERS
    ORCH --> RP
    RP --> RPT[reports/]
    ORCH --> CS
    EV --> RPT
```

---

## 12. Day-in-the-life workflows

### 12.1 Analyst investigates one damaged file

```bash
py -m src.gearbox_analyst investigate data/Damaged/D1.mat
# optional:
py -m src.gearbox_analyst investigate data/Damaged/D1.mat --narrate --trace
```

### 12.2 Engineer updates knowledge from a new ISO PDF

```bash
# copy PDF to docs/research/inbox/
py -m src.gearbox_analyst knowledge compile --full-document
# review knowledge/proposals/<id>/REVIEW.md
py -m src.gearbox_analyst knowledge publish --proposal <id>
py -m src.gearbox_analyst eval   # confirm no regression
```

### 12.3 CI / regression check

```bash
py -m pytest tests/ -v
py -m src.gearbox_analyst eval
py knowledge/_validate_consistency.py
```

### 12.4 Batch damaged folder

```bash
py -m src.gearbox_analyst investigate-batch data/Damaged --persist-cases
```

---

## 13. Package structure (code map)

```
src/gearbox_analyst/
│
├── interfaces/cli/          ← you type commands here
│   ├── app.py               ← routes to agentic | deterministic | knowledge
│   ├── agentic.py           ← investigate, eval, planner-gate
│   ├── deterministic.py     ← analyze, build-baselines, dev
│   └── knowledge.py         ← compile, publish, rollback
│
├── agent/                   ← investigation brain
│   ├── orchestrator.py      ← main loop
│   ├── planner.py           ← heuristic + LLM
│   └── policy.py            ← guardrails
│
├── tools/                   ← stable tool API
│   ├── registry.py
│   ├── implementations.py
│   └── schemas.py           ← LLM function definitions
│
├── domain/                  ← data models
│   ├── case.py              ← CaseState, AgentAction
│   ├── models.py            ← SignalBundle, Evidence, Hypothesis
│   └── constants.py         ← paths, sensor IDs, sample rate
│
├── capabilities/            ← deterministic engines
│   ├── signal_processing/   ← DSP + physics
│   ├── screening/           ← RMS vs baseline
│   ├── diagnostics/         ← analysis plan execution
│   ├── reasoning/           ← evidence + hypotheses
│   ├── reports/             ← markdown + sensor diagram
│   ├── evaluation/          ← benchmark harness
│   ├── trend/               ← D-series drift
│   └── knowledge_compile/   ← LLM extract + publish
│
└── infrastructure/
    ├── loaders/             ← .mat + JSON knowledge
    ├── llm/                 ← planner client, narrator, RAG index
    ├── persistence/         ← case_store
    └── observability/       ← trace logging
```

---

## 14. Configuration surface

| Concern | Offline default | Optional upgrade |
|---------|-----------------|------------------|
| Planner | Heuristic (no API) | `--planner llm` after planner-gate |
| Narration | Template summary | `--narrate` + Ollama/Groq/OpenAI |
| Research RAG | Off | `--narrate --rag` |
| Trace logs | Off | `--trace` or `ANALYST_TRACE=1` |
| Knowledge updates | Manual CLI | `knowledge compile` + LLM |
| Baselines | `build-baselines` | Re-run when metrics change |

---

## 15. Glossary

| Term | Meaning |
|------|---------|
| **GRC** | NREL Gearbox Reliability Collaborative benchmark |
| **GMF** | Gear mesh frequency for a stage |
| **SER** | Sideband energy ratio (HSS scuffing indicator) |
| **IMS** | Intermediate-speed stage (weak single-file signatures) |
| **BPFI / BPFO** | Bearing inner/outer race defect frequencies |
| **CaseState** | Working memory for one investigation |
| **Evidence ID** | Auditable fact reference (`E001`, …) in reports |
| **Version snapshot** | Saved `knowledge/versions/vN` snapshot for rollback |

---

## 16. Where to go next

| Goal | Document |
|------|----------|
| Every CLI flag | [CLI_REFERENCE.md](CLI_REFERENCE.md) |
| Investigation design | [architecture/AGENTIC.md](architecture/AGENTIC.md) |
| JSON schema mapping | [KNOWLEDGE_REQUIREMENTS.md](KNOWLEDGE_REQUIREMENTS.md) |
| Folder layout | [architecture/FOLDER_STRUCTURE.md](architecture/FOLDER_STRUCTURE.md) |
| Knowledge workflow | [architecture/KNOWLEDGE_VERSIONING.md](architecture/KNOWLEDGE_VERSIONING.md) |
| Sensor figure assets | [assets/nrel_grc_sensors/README.md](assets/nrel_grc_sensors/README.md) |

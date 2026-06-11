---
name: Phase 1 Vertical Slice
overview: "Build a Python Phase 1 end-to-end pipeline using existing data/Healthy and data/Damaged .mat files. Each implementation step includes a plain-language explanation so you can present exactly what the POC does — physics + rules + knowledge, not black-box AI."
todos:
  - id: inspect-mat
    content: "DONE — inspected .mat files; add data_loader_metadata.json with findings below"
    status: completed
  - id: scaffold-src
    content: Create src/ package layout (core, loaders, analysis, planner, reasoning, reporting) + requirements.txt
    status: completed
  - id: loaders
    content: Implement loaders/knowledge.py, loaders/signal.py, loaders/baseline_store.py + data_loader_metadata.json
    status: completed
  - id: analysis-tools
    content: Implement analysis/time_domain, frequency, physics + analysis/baseline_builder.py
    status: completed
  - id: planner
    content: Implement planner/screening.py and planner/planner.py (tool selection)
    status: completed
  - id: reasoning
    content: Implement reasoning/evidence.py, failure_knowledge.py, hypotheses.py
    status: completed
  - id: reporting-cli
    content: Implement reporting/report.py + src/pipeline.py CLI; validate on data/Damaged/D1.mat
    status: completed
isProject: false
---

# Phase 1 Vertical Slice — with teaching guide

## Current folder structure (inspected)

```
gear_box_analyst_poc/
├── SYSTEM_DESIGN.md              # Architecture vision (no code yet)
├── KNOWLEDGE_REQUIREMENTS.md     # What knowledge files should contain
├── data/
│   ├── Healthy/                  # 10 files, ~133 MB each
│   │   ├── H1.mat … H10.mat
│   └── Damaged/                  # 10 files, ~148 MB each
│       ├── D1.mat … D10.mat
├── knowledge/                    # 11 JSON files + _validate_consistency.py
│   ├── component_registry.json   # Canonical IDs (start here when confused)
│   ├── frequency_reference.json  # Shaft speeds, GMF, bearing defect Hz
│   ├── gear_failures.json        # What each failure looks like in vibration
│   ├── hypothesis_rules.json     # If X evidence → suspect Y failure
│   ├── baselines.json            # EMPTY today — filled by baseline builder
│   └── … (8 more)
├── src/                          # EXISTS but EMPTY — all Python code goes here
├── reports/                      # Will hold generated .md reports (create on build)
└── .cursor/plans/                # Plan documents
```

**Not yet present:** `requirements.txt`, `.gitignore`, `reports/`, any Python modules under `src/`.

---

## Data inspection results (completed)

| Property | Healthy (`H1.mat`) | Damaged (`D1.mat`) |
|----------|-------------------|-------------------|
| Sensors | AN3–AN10 | AN3–AN10 |
| Extra channels | `Speed` only | `Speed`, `Torque` |
| Samples per sensor | 2,400,000 | 2,400,000 |
| Duration at 40 kHz | **60 seconds** (1 minute per file) | 60 seconds |
| Units | m/s² (no scaling per NREL PDF) | m/s² |
| `Speed` channel | **Not RPM** (range ~−0.4 to 5.3) | **HSS RPM** (~1793–1806, mean ~1800) |
| Example AN3 RMS | 1.13 m/s² | 2.88 m/s² (**~2.5× higher**) |

**Important loader rule:** NREL PDF §3.3 states healthy `Speed` format differs from damaged. For Phase 1:
- **Damaged files:** use `Speed` array mean as HSS rpm
- **Healthy files:** use nominal **1800 rpm** from [`gearbox_kinematics.json`](d:\MI\Onyx\POCs\gear_box_analyst_poc\knowledge\gearbox_kinematics.json) (test condition Table 4)

**Paths in plan/CLI:** use `data/Healthy/` and `data/Damaged/` (capital letters — matches your disk).

---

## What this POC actually is (for your explanations)

This is **not** a neural network learning from scratch. Phase 1 is:

1. **Physics** — gearboxes vibrate at predictable frequencies (shaft speed, gear mesh, bearing defects)
2. **Knowledge** — JSON files encode NREL gearbox layout, failure modes, and rules
3. **Signal processing** — math on waveforms (RMS, FFT, envelope) — standard vibration analysis since the 1970s
4. **Rules** — if evidence matches a pattern, raise a hypothesis (like a checklist an analyst uses)
5. **AI (later, Phase 2+)** — an LLM can *explain* the evidence in analyst language; it does not invent the physics

```mermaid
flowchart LR
  subgraph inputs [Inputs]
    Wave["Vibration waveforms"]
    KB["Knowledge JSON"]
  end
  subgraph math [Signal processing - not AI]
    RMS[RMS / Kurtosis]
    FFT[FFT spectrum]
    Env[Envelope demod]
  end
  subgraph logic [Rule engine - not AI]
    Rules[Hypothesis rules]
  end
  subgraph out [Output]
    Report[Analyst report]
  end
  Wave --> RMS --> Rules
  Wave --> FFT --> Rules
  Wave --> Env --> Rules
  KB --> Rules
  Rules --> Report
```

---

## Pipeline — what each step does (teaching script)

Use this when explaining the POC to stakeholders.

### Step 0 — Knowledge base (already built)

**What it is:** Structured facts about the NREL gearbox — where sensors sit, gear tooth counts, known damage from teardown, target frequencies.

**Analogy:** The machine's medical chart + anatomy poster. The software reads it; it does not guess gear teeth.

**Key files:** [`component_registry.json`](d:\MI\Onyx\POCs\gear_box_analyst_poc\knowledge\component_registry.json), [`frequency_reference.json`](d:\MI\Onyx\POCs\gear_box_analyst_poc\knowledge\frequency_reference.json), [`gear_failures.json`](d:\MI\Onyx\POCs\gear_box_analyst_poc\knowledge\gear_failures.json).

---

### Step 1 — `loaders/` + `data_loader_metadata.json`

**What we build:** [`loaders/knowledge.py`](src/loaders/knowledge.py) loads all JSON; [`loaders/signal.py`](src/loaders/signal.py) reads `.mat` files; [`loaders/baseline_store.py`](src/loaders/baseline_store.py) reads/writes `baselines.json`.

**What you say:** *"We load the engineering reference data once at startup. Every analysis tool asks this layer for frequencies and failure definitions — single source of truth."*

**Plain terms:**
- **JSON** = human-readable config the program reads
- **No ML here** — just file loading and lookups

---

### Step 2 — `loaders/signal.py` (read `.mat` files)

**What we build:** Read `H1.mat` / `D1.mat` → a `SignalBundle` object (see `core/types.py`) with 8 sensor waveforms + sample rate + rpm.

**What you say:** *"Accelerometers on the gearbox shell recorded vibration every 25 microseconds (40,000 times per second). Each `.mat` file is one minute of that data for all 8 sensors."*

**Plain terms:**
- **Accelerometer** = measures shaking (m/s²)
- **AN3–AN10** = sensor names (AN3/AN4 on ring gear, AN7 on high-speed shaft, etc.)
- **Waveform** = list of acceleration values over time
- **`.mat`** = MATLAB binary format; scipy reads it in Python

**Teaching moment — healthy vs damaged AN3 RMS:** Healthy ~1.1, Damaged ~2.9 → the damaged gearbox shakes more at the ring gear sensor. That's the kind of clue screening looks for.

---

### Step 3 — `analysis/` (the "physics math")

Each tool answers one analyst question.

| Tool | Analyst question | Plain explanation |
|------|------------------|-------------------|
| **RMS** | "How energetic is the vibration overall?" | Average shake intensity — like loudness for vibration |
| **Kurtosis** | "Are there sharp impacts?" | Sensitive to spikes; used for cracks/impacts, weak for early bearing wear |
| **FFT** | "At which frequencies does it shake?" | Converts time → frequency spectrum; reveals spinning/meshing rates |
| **Band energy** | "How strong is vibration near 660 Hz?" | Zooms into frequency band around **gear mesh frequency (GMF)** |
| **GMF** | "What frequency should gears mesh at?" | Teeth × shaft speed — e.g. HSS 30 Hz × 22 pinion teeth ≈ 660 Hz |
| **Sidebands / SER** | "Are gear damage sidebands growing?" | Healthy gear: clean tone; damaged: extra peaks spaced at shaft speed |
| **Envelope** | "Are bearing impacts hidden in high frequency?" | Demodulates high-frequency bursts — standard bearing fault method |
| **BPFO/BPFI** | "Which bearing race is damaged?" | Defect frequencies calculated from bearing geometry + shaft speed |

**What you say:** *"These are the same techniques a vibration analyst uses in software like MATLAB or commercial CM systems. We automate the calculations and compare to baselines."*

---

### Step 4 — `analysis/baseline_builder.py` (learn "normal" from healthy data)

**What we build:** Run analysis tools on `H1.mat`–`H10.mat` → [`loaders/baseline_store.py`](src/loaders/baseline_store.py) writes [`baselines.json`](d:\MI\Onyx\POCs\gear_box_analyst_poc\knowledge\baselines.json).

**What you say:** *"Before calling something abnormal, we measure ten one-minute healthy recordings and store median RMS, kurtosis, and key spectral energies. That's our 'normal' reference."*

**Plain terms:**
- **Baseline** = healthy fingerprint
- **Median of H1–H10** = robust against one odd file
- **Not machine learning** — descriptive statistics

**Why this is the critical next code step:** Without baselines, the system cannot do SYSTEM_DESIGN step 3 ("compare against healthy baseline").

---

### Step 5 — `planner/screening.py` (Screening agent)

**What we build:** Compare each sensor's RMS on a damaged file to baseline × 2.0 → flag "alarm" sensors.

**What you say:** *"Screening is a fast first pass: which sensors look nothing like healthy? Only those get expensive spectral analysis."*

**Example expectation on D1:** AN3, AN6, AN7, AN9 likely flag (elevated vs healthy).

---

### Step 6 — `planner/planner.py` (Analysis planner)

**What we build:** If AN9 flagged → run envelope + bearing frequency check for HS-SH-B/C. If AN7 flagged → run GMF 660 Hz + SER.

**What you say:** *"The planner is a decision tree, not an AI agent yet. It picks which math to run based on which sensor and component is suspect."*

---

### Step 7 — `reasoning/evidence.py` (Evidence engine)

**What we build:** Structured `Evidence` objects (defined in `core/types.py`): `{sensor: AN7, metric: SER, value: 3.2, threshold: 1.0, status: alarm}`.

**What you say:** *"Every claim in the report must trace to a numbered evidence object — auditable like an engineering log."*

---

### Step 8 — `reasoning/hypotheses.py` + `reasoning/failure_knowledge.py`

**What we build:** [`hypotheses.py`](src/reasoning/hypotheses.py) matches evidence against [`hypothesis_rules.json`](d:\MI\Onyx\POCs\gear_box_analyst_poc\knowledge\hypothesis_rules.json). [`failure_knowledge.py`](src/reasoning/failure_knowledge.py) enriches hypotheses with descriptions and actions from [`gear_failures.json`](d:\MI\Onyx\POCs\gear_box_analyst_poc\knowledge\gear_failures.json).

**Example rule:** If AN7 shows SER > 1 at 660 Hz GMF → hypothesis **scuffing** on HS gear set (known NREL damage #1).

**What you say:** *"Reasoning is 'if this pattern, then this failure mode' — weighted confidence, same logic an analyst documents in a report."*

**Known ground truth to validate on D1–D10:**
- Damage #1: HSS gear scuffing → AN7 SER / GMF harmonics
- Damage #2: HS downwind bearing overheating → AN9 envelope BPFO/BPFI
- Damage #3–7: IMS gears, IMS bearings, planetary ring/sun, planet carrier bearing

---

### Step 9 — `reporting/report.py` (Report generator)

**What we build:** Markdown report: health summary, sensor table, ranked hypotheses, recommended actions.

**What you say:** *"The report is the deliverable. Phase 2 can add an LLM to polish prose, but evidence and conclusions come from the rule engine."*

---

## `src/` package layout (maps to SYSTEM_DESIGN)

Your suggested structure, refined to mirror [SYSTEM_DESIGN.md](d:\MI\Onyx\POCs\gear_box_analyst_poc\SYSTEM_DESIGN.md) one-to-one:

```mermaid
flowchart TB
  subgraph loaders_pkg [loaders/]
    KL[knowledge.py]
    SL[signal.py]
    BS[baseline_store.py]
  end
  subgraph planner_pkg [planner/]
    SCR[screening.py]
    PL[planner.py]
  end
  subgraph analysis_pkg [analysis/]
    TD[time_domain.py]
    FR[frequency.py]
    PH[physics.py]
    BB[baseline_builder.py]
  end
  subgraph reasoning_pkg [reasoning/]
    EV[evidence.py]
    FK[failure_knowledge.py]
    HY[hypotheses.py]
  end
  subgraph reporting_pkg [reporting/]
    RP[report.py]
  end
  SL --> SCR
  SCR --> PL
  PL --> TD
  PL --> FR
  PL --> PH
  TD --> EV
  FR --> EV
  PH --> EV
  EV --> HY
  FK --> HY
  HY --> RP
  KL -.-> PL
  KL -.-> PH
  KL -.-> HY
  BS -.-> SCR
```

```
gear_box_analyst_poc/
├── data/
│   ├── Healthy/          H1.mat … H10.mat
│   └── Damaged/          D1.mat … D10.mat
├── knowledge/            JSON knowledge base (unchanged)
│   └── data_loader_metadata.json   # NEW — .mat contract from inspection
├── reports/              Generated .md reports (gitignored)
├── requirements.txt
├── .gitignore
└── src/
    ├── __init__.py
    ├── __main__.py           # enables: py -m src
    ├── pipeline.py           # CLI orchestrator — wires all packages together
    │
    ├── core/                 # Shared data shapes (easy to explain in demos)
    │   ├── __init__.py
    │   ├── types.py          # SignalBundle, Evidence, Hypothesis, AnalysisResult
    │   └── constants.py      # SENSOR_IDS, FS_HZ=40000, paths
    │
    ├── loaders/              # SYSTEM_DESIGN: Signal Loader + knowledge I/O
    │   ├── __init__.py
    │   ├── knowledge.py      # Load JSON, resolve aliases & bearing inherits
    │   ├── signal.py         # Read .mat → SignalBundle
    │   └── baseline_store.py # Read/write baselines.json
    │
    ├── analysis/             # SYSTEM_DESIGN: Analysis Tools
    │   ├── __init__.py
    │   ├── time_domain.py    # RMS, kurtosis, crest factor
    │   ├── frequency.py      # FFT, band energy, peak detection
    │   ├── physics.py        # GMF, sidebands/SER, envelope, bearing peaks
    │   └── baseline_builder.py  # Batch H1–H10 → baseline_store
    │
    ├── planner/              # SYSTEM_DESIGN: Screening Agent + Analysis Planner
    │   ├── __init__.py
    │   ├── screening.py      # Fast RMS vs baseline → flagged sensors
    │   └── planner.py        # Flagged sensors → which analysis tools to run
    │
    ├── reasoning/            # SYSTEM_DESIGN: Evidence + Failure Knowledge + Reasoning
    │   ├── __init__.py
    │   ├── evidence.py       # Collect AnalysisResults → Evidence list
    │   ├── failure_knowledge.py  # Lookup gear_failures.json for symptoms/actions
    │   └── hypotheses.py     # Apply hypothesis_rules.json + confidence scoring
    │
    └── reporting/            # SYSTEM_DESIGN: Report Generator
        ├── __init__.py
        └── report.py         # Evidence + hypotheses → markdown report
```

### Why add `core/`?

Not in your original list, but useful for a POC you need to **explain**:
- One place for `SignalBundle`, `Evidence`, `Hypothesis` dataclasses
- Reports and tests reference the same types
- When you demo: *"Data flows as named objects between folders, not loose dictionaries"*

### Package responsibilities (one-liner each)

| Folder | SYSTEM_DESIGN step | What it does |
|--------|-------------------|--------------|
| `loaders/` | Signal Loader | Get data **into** the system (`.mat` + JSON knowledge) |
| `planner/` | Screening + Planner | Decide **what** to analyze and **which tools** to run |
| `analysis/` | Analysis Tools | Run the **math** on waveforms |
| `reasoning/` | Evidence + Failure Knowledge + Reasoning | Turn numbers into **fault hypotheses** with confidence |
| `reporting/` | Report Generator | Turn hypotheses into a **human-readable report** |
| `pipeline.py` | (orchestration) | Runs the full chain for CLI commands |

### Import direction (keep layers clean)

```
loaders  →  core
analysis →  core, loaders
planner  →  core, loaders, analysis
reasoning → core, loaders, analysis
reporting → core, reasoning
pipeline →  all of the above
```

No circular imports: lower layers never import from `reasoning` or `reporting`.

---

## CLI (corrected paths)

```bash
py -m src build-baselines --healthy-dir data/Healthy
py -m src analyze data/Damaged/D1.mat --output reports/
```

(`__main__.py` delegates to `pipeline.py`)

---

## Success criteria

- [`baselines.json`](d:\MI\Onyx\POCs\gear_box_analyst_poc\knowledge\baselines.json) populated from H1–H10 (no null time_domain values)
- `D1.mat` report cites real evidence (e.g. AN3 RMS ~2.5× baseline, AN7 SER elevated, AN9 bearing peaks)
- At least two Table 5 damage hypotheses ranked (HSS scuffing + HS downwind bearing)
- You can walk through the report and explain every line using the teaching table above

---

## Development process — how we'll work together

For **each step**, implementation will include:

1. **What we're building** (one sentence)
2. **Why it matters** (link to SYSTEM_DESIGN step)
3. **Physics primer** (2–3 sentences, no jargon wall)
4. **Code** (minimal, readable)
5. **Quick test** on `H1.mat` or `D1.mat` with printed numbers you can verify
6. **What to tell your audience** (one paragraph script)

---

## After Phase 1 slice

1. Run all D1–D10 → trend / consistency check vs NREL teardown
2. Tune thresholds (SER, BPFI prominence)
3. Phase 2: LLM narrates over evidence JSON (still no black-box diagnosis)
4. Optional: plots (spectrum overlays healthy vs damaged) for presentations

---

## Estimated effort

| Step | Effort |
|------|--------|
| Metadata + loaders | 2–3 hours |
| Analysis tools + baselines | 3–4 hours |
| Screening → report | 3–4 hours |
| **Total** | **~2 days** |

Inspect-mat is **done**; next implementation step is **scaffold `src/` packages**, then **`loaders/`** + `data_loader_metadata.json`.

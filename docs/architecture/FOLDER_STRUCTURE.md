# Folder Structure

Industry-grade layout for the agentic vibration analyst application.

```
gear_box_analyst_poc/
├── knowledge/                    # Versioned engineering knowledge (JSON)
│   ├── manifest.json             # active_version, history, research_inventory
│   ├── active/                   # Live JSON loaded at runtime (15 files)
│   ├── versions/v1 … v5/         # Immutable snapshots
│   ├── proposals/                # Compile output awaiting review
│   └── _validate_consistency.py  # Cross-reference validator
├── golden_knowledge/v5/          # Frozen kit (export/restore)
├── data/
│   ├── Healthy/                  # H1.mat – H10.mat
│   └── Damaged/                  # D1.mat – D10.mat
├── reports/                      # Generated markdown + eval JSON
├── case_store/                   # Persisted investigation JSON
├── docs/
│   ├── END_TO_END_GUIDE.md       # Visual walkthrough (start here)
│   ├── CLI_REFERENCE.md
│   ├── KNOWLEDGE_REQUIREMENTS.md
│   ├── architecture/             # Design documents
│   ├── research/
│   │   ├── inbox/                # New sources → compile
│   │   ├── staged/               # Post-compile, pre-publish
│   │   ├── integrated/           # Post-publish
│   │   ├── base-documents/       # Seed markdown for bootstrap
│   │   └── *.md                  # RAG corpus for narrator
│   └── assets/nrel_grc_sensors/  # Sensor diagram PNGs + layout JSON
├── scripts/                      # Sensor image extraction, layout calibration
├── tests/                        # pytest suite
├── pyproject.toml
├── .env.example
└── src/
    ├── __main__.py               # py -m src
    └── gearbox_analyst/
        ├── __main__.py           # py -m src.gearbox_analyst
        ├── agent/                # Orchestrator, planner, policy
        ├── tools/                # Tool registry, schemas, implementations
        ├── domain/               # Models, CaseState, constants
        ├── capabilities/
        │   ├── signal_processing/
        │   ├── screening/
        │   ├── diagnostics/
        │   ├── reasoning/
        │   ├── reports/
        │   ├── evaluation/
        │   ├── trend/
        │   └── knowledge_compile/
        ├── infrastructure/       # Loaders, LLM, persistence, trace
        └── interfaces/cli/       # app.py router, agentic, deterministic, knowledge
```

## Entry points

| Command | Router | Description |
|---------|--------|-------------|
| `py -m src.gearbox_analyst investigate …` | agentic | Agentic investigation loop |
| `py -m src.gearbox_analyst eval` | agentic | Benchmark scorecard |
| `py -m src.gearbox_analyst knowledge …` | knowledge | Compile, publish, golden kit |
| `py -m src analyze …` | deterministic | Fixed one-shot pipeline |
| `py -m src build-baselines` | deterministic | Healthy RMS baselines |
| `py -m src dev …` | deterministic | Smoke tests |
| `py -m src` | app.py | Same as `src.gearbox_analyst` |
| `gearbox-analyst …` | app.py | Console script after `pip install -e .` |

## CLI routing (`interfaces/cli/app.py`)

- `knowledge` → `knowledge.py`
- Agentic: `investigate`, `investigate-batch`, `cases`, `tools`, `eval`, `planner-gate`
- Everything else → `deterministic.py` (`analyze`, `build-baselines`, `dev`)

## Runtime data dependencies

Before investigating damaged recordings:

1. `knowledge/active/` — all 15 JSON files present (use `knowledge golden restore --yes` or ship with repo)
2. `knowledge/active/baselines.json` — run `build-baselines` once
3. `data/Damaged/*.mat` — benchmark recordings

## Output locations

| Path | Contents |
|------|----------|
| `reports/` | `*_agentic_report_*.md`, `*_analysis_report_*.md`, `*_sensor_map_*.png`, `eval_results.json` |
| `case_store/` | `{uuid}.json` investigation audit trails |

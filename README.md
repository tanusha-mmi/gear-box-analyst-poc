# Gearbox Agentic Vibration Analyst (POC)

Agentic investigation loop over the **NREL GRC** wind-turbine gearbox benchmark — load `.mat` recordings, screen against healthy baselines, run physics-informed analyses, score failure hypotheses from versioned engineering knowledge, and produce explainable analyst-style reports.

**Current state:** active knowledge **v5**, heuristic planner (default), optional LLM planner/narrator, knowledge compile pipeline, golden kit restore, sensor map annotations in reports.

## Setup

```bash
copy .env.example .env
py -m pip install -e ".[dev]"
py -m src dev scaffold-check
py -m src build-baselines
```

`build-baselines` computes RMS thresholds from `data/Healthy/H1–H10` into `knowledge/active/baselines.json` (required before screening damaged recordings).

## Quick start

```bash
# Single damaged recording (heuristic planner, no API key)
py -m src.gearbox_analyst investigate data/Damaged/D1.mat

# Full benchmark scorecard
py -m src.gearbox_analyst eval

# Tests
pytest
```

## CLI entry points

All equivalent:

```bash
py -m src.gearbox_analyst <command> ...
py -m src <command> ...
gearbox-analyst <command> ...    # after pip install -e .
```

## Documentation

| Document | Purpose |
|----------|---------|
| [END_TO_END_GUIDE.md](docs/END_TO_END_GUIDE.md) | **Visual walkthrough** — diagrams from data input to report |
| [CLI_REFERENCE.md](docs/CLI_REFERENCE.md) | All commands and flags |
| [architecture/AGENTIC.md](docs/architecture/AGENTIC.md) | Investigation loop, tools, planners |
| [architecture/SYSTEM_DESIGN.md](docs/architecture/SYSTEM_DESIGN.md) | Goals, components, data flow |
| [architecture/FOLDER_STRUCTURE.md](docs/architecture/FOLDER_STRUCTURE.md) | Repository layout |
| [architecture/KNOWLEDGE_VERSIONING.md](docs/architecture/KNOWLEDGE_VERSIONING.md) | Compile → publish → rollback workflow |
| [KNOWLEDGE_REQUIREMENTS.md](docs/KNOWLEDGE_REQUIREMENTS.md) | Engineering knowledge schema (mapped to JSON) |
| [research/README.md](docs/research/README.md) | How to add research sources |

## Optional LLM features

Set `OLLAMA_API_KEY` in `.env` (or run local Ollama), then:

```bash
py -m src.gearbox_analyst investigate data/Damaged/D1.mat --narrate --rag
py -m src.gearbox_analyst planner-gate
py -m src.gearbox_analyst investigate data/Damaged/D1.mat --planner llm
py -m src.gearbox_analyst knowledge compile
```

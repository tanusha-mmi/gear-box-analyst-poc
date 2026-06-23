# Gearbox Analyst — Command Reference

All commands run from the project root (`gear_box_analyst_poc/`).

**Entry points** (equivalent):

```bash
py -m src.gearbox_analyst <command> ...
py -m src <command> ...
gearbox-analyst <command> ...    # after: py -m pip install -e .
```

Loads `.env` automatically (API keys, trace flags).

---

## Setup

| Command | What it does |
|---------|----------------|
| `py -m pip install -e ".[dev]"` | Install package + pytest dev dependencies |
| `copy .env.example .env` | Create local env file for `OLLAMA_API_KEY` and options |

### Environment variables (`.env`)

| Variable | Purpose |
|----------|---------|
| `OLLAMA_API_KEY` | LLM planner, narrator, knowledge compile (Ollama Cloud) |
| `OLLAMA_BASE_URL` | `https://ollama.com/v1` (cloud) or `http://localhost:11434/v1` (local) |
| `ANALYST_LLM_MODEL` | Cloud default `gpt-oss:20b`; local Ollama default `llama3.3` |
| `ANALYST_LLM_PROVIDER` | Force `ollama` \| `groq` \| `openai` when multiple keys exist |
| `GROQ_API_KEY` / `OPENAI_API_KEY` | Optional LLM fallbacks |
| `ANALYST_FORCE_LLM=1` | Bypass planner gate for `--planner llm` (dev only) |
| `ANALYST_TRACE=1` | JSON tool-call logs on stderr (or use `--trace`) |
| `KNOWLEDGE_COMPILE_MAX_DOC_CHARS` | Cap document text sent to compile LLM |
| `KNOWLEDGE_COMPILE_CHUNK_CHARS` | Chunk size for `--full-document` PDF compile |

---

## Agentic investigation (primary)

Runs the investigation loop: plan → tool calls → evidence → hypotheses → report.

### `investigate`

Run one agentic investigation on a `.mat` recording.

```bash
py -m src.gearbox_analyst investigate data/Damaged/D1.mat
```

| Flag | Default | What it does |
|------|---------|----------------|
| `--planner heuristic\|llm` | `heuristic` | Rule-based planner (no API key) or LLM tool-calling planner |
| `--output DIR` | `reports/` | Report output folder |
| `--focus SENSOR ...` | — | Limit deep-dives to sensors (e.g. `AN9 AN7`) |
| `--max-steps N` | `22` | Max tool calls before forced conclusion |
| `--narrate` | off | LLM prose executive summary (falls back to template without API key) |
| `--rag` | off | Include `docs/research/` excerpts when narrating |
| `--trace` | off | Structured JSON investigation logs on stderr |

**Writes:** timestamped `reports/{stem}_agentic_report_{timestamp}.md`, `case_store/{case_id}.json`

---

### `investigate-batch`

Run agentic investigation on every `.mat` in a folder.

```bash
py -m src.gearbox_analyst investigate-batch data/Damaged
```

| Flag | Default | What it does |
|------|---------|----------------|
| `directory` | `data/Damaged` | Folder containing `.mat` files |
| `--glob PATTERN` | `*.mat` | File pattern within directory |
| `--planner` | `heuristic` | Same as `investigate` |
| `--output DIR` | `reports/` | Report output folder |
| `--max-steps N` | `22` | Max steps per recording |
| `--narrate` / `--rag` / `--trace` | off | Same as `investigate` |
| `--persist-cases` | off | Save each case to `case_store/` (default off for batch) |

**Prints:** summary table of status, steps, and top finding per file.

---

### `eval`

Batch benchmark: investigate all `D1–D10` + `H1–H10`, score vs NREL ground truth.

```bash
py -m src.gearbox_analyst eval
```

| Flag | Default | What it does |
|------|---------|----------------|
| `--planner heuristic\|llm` | `heuristic` | Planner for every recording |
| `--output PATH` | `reports/eval_results.json` | Scorecard JSON path |
| `--write-reports` | off | Also write agentic markdown reports |
| `--reports-dir DIR` | `reports/` | Report folder when `--write-reports` |
| `--persist-cases` | off | Save each case to `case_store/` |

**Writes:** `eval_results.json` with pass rates, failure-mode hits, evidence coverage.

---

### `planner-gate`

Compare heuristic vs LLM planner on full benchmark; approve or block `--planner llm`.

```bash
py -m src.gearbox_analyst planner-gate
```

| Flag | Default | What it does |
|------|---------|----------------|
| `--output PATH` | `reports/planner_gate.json` | Gate result JSON |

Requires `OLLAMA_API_KEY` (or local Ollama) for the LLM leg. Without it, status is `skipped`.

---

### `cases list`

List persisted investigations in `case_store/`.

```bash
py -m src.gearbox_analyst cases list
```

---

### `tools`

List agent tools available to the planner (load, screen, analyze, knowledge query, trend, etc.).

```bash
py -m src.gearbox_analyst tools
```

---

## Knowledge versioning

Manual pipeline to update engineering JSON from research markdown. **Does not run automatically** during investigate.

### `knowledge status`

Show active version, research source folders (inbox / staged / integrated), saved versions, open proposals.

```bash
py -m src.gearbox_analyst knowledge status
```

---

### `knowledge migrate`

Ensure `knowledge/active/` + `knowledge/versions/v1/` layout exists (idempotent).

```bash
py -m src.gearbox_analyst knowledge migrate
```

---

### `knowledge compile`

Scan all pending files in `docs/research/inbox/` (`.md` and `.pdf`), LLM-extract proposed JSON patches, write review artifact. **Does not change live knowledge.**

```bash
py -m src.gearbox_analyst knowledge compile
```

| Flag | What it does |
|------|----------------|
| `--dry-run` | List inbox files without calling LLM |
| `--limit N` | Process only first N files (debug only; omit to process all) |
| `--bootstrap-graph` | LLM-generate `knowledge_graph.json` + `reasoning.json` from inbox (from scratch if empty) |
| `--full-document` | Extract all PDF pages and compile via chunked LLM passes (no truncation) |

On success per file, moves it from `inbox/` → `staged/{proposal_id}/`.

Requires `OLLAMA_API_KEY` or local Ollama.

**Writes:** `knowledge/proposals/{id}/proposal.json`, `REVIEW.md`, `sources/`

---

### `knowledge publish`

Apply a reviewed proposal → new knowledge version `vN+1`.

```bash
py -m src.gearbox_analyst knowledge publish --proposal 2026-06-11T17-58-20
```

| Flag | What it does |
|------|----------------|
| `--proposal ID` | Proposal folder name under `knowledge/proposals/` (required) |
| `--skip-eval` | Skip benchmark eval regression gate (dev only) |
| `--skip-tests` | Skip pytest gate (dev only; incomplete knowledge) |

**Runs:** consistency validate → `pytest` (unless skipped) → eval gate (unless skipped). On success: snapshots old `active/` to `versions/`, bumps manifest, moves staged sources to `docs/research/integrated/`. On failure: rolls back `active/`.

---

### `knowledge rollback`

Restore `knowledge/active/` from a saved version.

```bash
py -m src.gearbox_analyst knowledge rollback --version v1
```

| Flag | What it does |
|------|----------------|
| `--version vN` | Version folder under `knowledge/versions/` (required) |
| `--skip-eval` | Skip eval gate on rollback |

Snapshots current `active/` before restoring. All version folders are kept on disk.

---

### `knowledge reset-for-compile`

Backup `knowledge/` and reset all compile-target JSON (14 files; `baselines.json` preserved). Use before a from-scratch compile.

```bash
py -m src.gearbox_analyst knowledge reset-for-compile --dry-run
py -m src.gearbox_analyst knowledge reset-for-compile --yes
```

| Flag | What it does |
|------|----------------|
| `--dry-run` | Preview what would be reset |
| `--yes` | Confirm reset (required unless `--dry-run`) |

Typical next step: `knowledge compile --bootstrap-graph --full-document`

---

### `knowledge golden`

Frozen golden kits — export, verify, or restore exact knowledge snapshots (`golden_knowledge/v5/`).

```bash
py -m src.gearbox_analyst knowledge golden export
py -m src.gearbox_analyst knowledge golden verify
py -m src.gearbox_analyst knowledge golden restore --yes
```

| Subcommand | Flags | What it does |
|------------|-------|----------------|
| `export` | `--version v5` (default) | Freeze `knowledge/versions/v5/` + manifest + checksums into `golden_knowledge/v5/` |
| `verify` | `--version v5` | Check PDFs, vibration data, sensor assets, and golden checksums |
| `restore` | `--yes`, `--verify-only`, `--skip-eval` | Rebuild `knowledge/` from golden kit (backs up existing first) |

---

## Deterministic pipeline (Phase 1)

Fixed one-shot pipeline (no agent loop). Useful for comparison and baselines.

### `analyze`

Run screening → analysis plan → evidence → hypotheses → deterministic markdown report.

```bash
py -m src analyze data/Damaged/D1.mat
```

| Flag | Default | What it does |
|------|---------|----------------|
| `--output DIR` | `reports/` | Report output folder |

**Writes:** timestamped `reports/{stem}_analysis_report_{timestamp}.md`

---

### `build-baselines`

Compute healthy RMS/feature baselines from `H1–H10` into `knowledge/active/baselines.json`.

```bash
py -m src build-baselines
```

| Flag | Default | What it does |
|------|---------|----------------|
| `--healthy-dir DIR` | `data/Healthy` | Folder of healthy `.mat` files |

Required before meaningful RMS screening on damaged recordings.

---

## Development / verification (`dev`)

Subcommands for smoke-testing loaders, analysis, and reasoning without the full agent.

```bash
py -m src dev <subcommand>
```

| Subcommand | What it does |
|------------|----------------|
| `scaffold-check` | Verify `knowledge/`, `data/`, and package folders exist |
| `load-test` | Load knowledge + sample healthy/damaged `.mat` files |
| `analysis-test [mat_file]` | Run DSP analysis tools on one file (default `H1.mat`) |
| `planner-test [mat_file]` | Screen + show analysis plan (default `D1.mat`) |
| `planner-test --execute` | Also run planned deep-dive analyses |
| `reasoning-test [mat_file]` | Full screen → analyze → evidence → hypotheses (default `D1.mat`) |

### `load-test` flags

| Flag | Default |
|------|---------|
| `--healthy PATH` | `data/Healthy/H1.mat` |
| `--damaged PATH` | `data/Damaged/D1.mat` |

---

## Testing & validation

| Command | What it does |
|---------|----------------|
| `py -m pytest tests/ -v` | Golden investigations, knowledge compile, golden kit, sensor diagram, reasoning schema |
| `py knowledge/_validate_consistency.py` | Validate JSON consistency in `knowledge/active/` |
| `py knowledge/_validate_consistency.py knowledge/versions/v1` | Validate a specific version snapshot |

---

## Quick recipes

**First-time health check**

```bash
py -m pip install -e ".[dev]"
py -m src dev scaffold-check
py -m pytest tests/ -v
```

**Single damaged recording (agentic)**

```bash
py -m src.gearbox_analyst investigate data/Damaged/D1.mat
```

**Full benchmark**

```bash
py -m src.gearbox_analyst eval
```

**Add research and update knowledge**

```bash
# 1. Add docs/research/inbox/my_paper.md
py -m src.gearbox_analyst knowledge compile
# 2. Review knowledge/proposals/.../REVIEW.md
py -m src.gearbox_analyst knowledge publish --proposal <id>
```

**Revert knowledge after a bad publish**

```bash
py -m src.gearbox_analyst knowledge status
py -m src.gearbox_analyst knowledge rollback --version v1
```

**LLM features (optional)**

```bash
# Set OLLAMA_API_KEY in .env
py -m src.gearbox_analyst investigate data/Damaged/D1.mat --narrate --rag
py -m src.gearbox_analyst planner-gate
py -m src.gearbox_analyst investigate data/Damaged/D1.mat --planner llm
```

---

## Output locations

| Path | Contents |
|------|----------|
| `reports/` | Agentic and deterministic reports, `eval_results.json`, `planner_gate.json` |
| `case_store/` | Persisted investigation JSON (action trace, hypotheses) |
| `knowledge/active/` | Live engineering JSON used at runtime |
| `knowledge/versions/vN/` | Immutable knowledge snapshots |
| `knowledge/proposals/` | Pending compile reviews |
| `docs/research/inbox/` | New sources awaiting `knowledge compile` |
| `docs/research/staged/` | Compiled sources awaiting `knowledge publish` |
| `docs/research/integrated/` | Published sources (in `knowledge/active/`) |
| `docs/research/*.md` | Published research corpus (RAG for `--narrate --rag`) |
| `golden_knowledge/v5/` | Frozen knowledge kit (export/restore) |
| `docs/assets/nrel_grc_sensors/` | Sensor diagram assets for report maps |

---

## Related docs

- [END_TO_END_GUIDE.md](END_TO_END_GUIDE.md) — visual walkthrough with diagrams
- [AGENTIC.md](architecture/AGENTIC.md) — architecture overview
- [KNOWLEDGE_VERSIONING.md](architecture/KNOWLEDGE_VERSIONING.md) — knowledge workflow detail
- [docs/research/README.md](research/README.md) — how to author inbox markdown

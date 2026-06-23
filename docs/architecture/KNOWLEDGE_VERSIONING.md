# Knowledge versioning

Engineering knowledge is versioned under `knowledge/`. Investigations **never** auto-update knowledge — you run explicit CLI commands.

**Current active version:** `v5` (see `knowledge/manifest.json`).

## Layout

```
knowledge/
  manifest.json              # active_version, history, research_inventory, eval baseline
  active/                    # live JSON loaded at runtime (15 files)
  versions/v1 … v5/          # immutable snapshots
  proposals/{id}/            # compile output awaiting review
    proposal.json
    REVIEW.md
    sources/

golden_knowledge/v5/         # frozen export (checksums, manifest, sources.json)

docs/research/
  inbox/                     # new .md / .pdf awaiting compile
  staged/{proposal_id}/      # compiled, awaiting publish
  integrated/                # published into knowledge/active/
  base-documents/            # seed corpus for bootstrap compile
  *.md                       # hand-authored RAG corpus (optional)
```

## The 15 knowledge files

| File | Role |
|------|------|
| `component_registry.json` | Gearbox components and IDs |
| `gearbox_structure.json` | Physical layout, stages |
| `gearbox_kinematics.json` | Gear ratios, tooth counts |
| `sensor_locations.json` | AN3–AN10 placement and monitored components |
| `frequency_reference.json` | GMF per stage, bearing defect frequencies |
| `bearing_catalog.json` | Bearing models per location |
| `gear_failures.json` | Failure mode definitions |
| `gearbox_damage_history.json` | NREL teardown damage locations |
| `analysis_tool_catalog.json` | Analysis tools and screening triggers |
| `hypothesis_rules.json` | Evidence → failure mode scoring rules |
| `reasoning.json` | Narrative reasoning chains per failure mode |
| `knowledge_graph.json` | Entity relationships |
| `sources_bibliography.json` | Citations and source IDs |
| `data_loader_metadata.json` | `.mat` loader hints |
| `baselines.json` | Healthy RMS stats (**not** patchable via compile; use `build-baselines`) |

Validate anytime:

```bash
py knowledge/_validate_consistency.py
py knowledge/_validate_consistency.py knowledge/versions/v5
```

## Workflow

```
docs/research/inbox/new_paper.pdf
        │
        ▼  knowledge compile [--bootstrap-graph] [--full-document]
knowledge/proposals/{id}/REVIEW.md
        │
        ▼  human review
        ▼  knowledge publish --proposal {id}
knowledge/active/  →  versions/v{N+1}/
docs/research/integrated/
```

1. Add markdown or PDF to `docs/research/inbox/` (see [research README](../research/README.md))
2. `py -m src.gearbox_analyst knowledge compile`
3. Review `knowledge/proposals/{id}/REVIEW.md`
4. `py -m src.gearbox_analyst knowledge publish --proposal {id}`
5. Investigations use the new `active_version` (shown on reports)

## Commands

| Command | Purpose |
|---------|---------|
| `knowledge status` | Active version, inbox/staged/integrated counts, proposals, LLM config |
| `knowledge migrate` | Ensure `active/` + `versions/v1/` exist |
| `knowledge compile` | LLM proposes JSON patches (needs `OLLAMA_API_KEY` or local Ollama) |
| `knowledge compile --dry-run` | List inbox without LLM |
| `knowledge compile --bootstrap-graph` | Seed `knowledge_graph.json` + `reasoning.json` from inbox |
| `knowledge compile --full-document` | Chunked full-PDF extraction (no truncation) |
| `knowledge reset-for-compile --yes` | Backup + clear compile-target JSON for from-scratch compile |
| `knowledge publish --proposal ID` | Apply patches, validate, pytest, eval gate |
| `knowledge publish --proposal ID --skip-eval` | Dev only — skip eval gate |
| `knowledge publish --proposal ID --skip-tests` | Dev only — skip pytest |
| `knowledge rollback --version vN` | Restore a saved version |
| `knowledge golden export` | Freeze `versions/v5` → `golden_knowledge/v5/` |
| `knowledge golden verify` | Check prerequisites and checksums |
| `knowledge golden restore --yes` | Rebuild `knowledge/` from golden kit |

## What compile can change

All files in `PATCHABLE_FILES` (everything except `baselines.json`):

- Rules, weights, disambiguation in `hypothesis_rules.json`
- Failure modes in `gear_failures.json`
- Frequencies, bearings, sensor metadata
- `knowledge_graph.json`, `reasoning.json` (especially with `--bootstrap-graph`)
- Bibliography entries in `sources_bibliography.json`

**Not changed by compile:** `baselines.json` (use `build-baselines`).

## Safety gates on publish

1. `knowledge/_validate_consistency.py` on `active/`
2. `pytest tests/` (unless `--skip-tests`)
3. Benchmark `eval` — damaged pass rate must not regress vs `manifest.last_eval_pass_rate`

Failed publish rolls back `active/` to the pre-publish snapshot.

## Golden kit

For reproducible environments or disaster recovery:

```bash
py -m src.gearbox_analyst knowledge golden export --version v5
py -m src.gearbox_analyst knowledge golden verify
py -m src.gearbox_analyst knowledge golden restore --yes
```

Golden restore backs up existing `knowledge/`, copies all 15 JSON files to `active/` and `versions/v5/`, restores manifest, and runs eval gate (unless `--skip-eval`).

## Rollback

```bash
py -m src.gearbox_analyst knowledge rollback --version v4
```

Snapshots the current `active/` before restoring the chosen version.

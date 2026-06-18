# Knowledge versioning

Engineering knowledge is versioned under `knowledge/`. Investigations **never** auto-update knowledge — you run explicit CLI commands.

## Layout

```
knowledge/
  manifest.json       # active_version, history, compiled_sources
  active/             # live JSON loaded at runtime
  versions/v1/        # immutable snapshots
  proposals/          # compile output awaiting review

docs/research/
  inbox/              # new .md / .pdf awaiting compile
  staged/             # compiled, awaiting publish (per proposal subfolder)
  integrated/         # published into knowledge/active/
  *.md                # hand-authored RAG corpus (optional)
```

## Workflow

1. Add markdown to `docs/research/inbox/` (see [research README](../research/README.md))
2. `py -m src.gearbox_analyst knowledge compile`
3. Review `knowledge/proposals/{id}/REVIEW.md`
4. `py -m src.gearbox_analyst knowledge publish --proposal {id}`
5. Investigations use the new `active_version` (shown on reports)

## Commands

| Command | Purpose |
|---------|---------|
| `knowledge status` | Active version, inbox count, proposals |
| `knowledge migrate` | Ensure `active/` + `versions/v1/` exist |
| `knowledge compile` | LLM proposes JSON patches (needs `OLLAMA_API_KEY` or local Ollama) |
| `knowledge compile --dry-run` | List inbox without LLM |
| `knowledge publish --proposal ID` | Apply patches, validate, pytest, eval gate |
| `knowledge publish --proposal ID --skip-eval` | Dev only — skip eval gate |
| `knowledge rollback --version v1` | Restore a saved version |

## What compile can change

- `sources_bibliography.json` — new citations
- `hypothesis_rules.json` — weights, rules, disambiguation
- `gear_failures.json` — failure modes
- `analysis_tool_catalog.json`, `frequency_reference.json` — when proposed

**Not changed by compile:** `baselines.json` (use `build-baselines`), kinematics/asset geometry unless you patch manually.

## Safety gates on publish

1. `knowledge/_validate_consistency.py` on `active/`
2. `pytest tests/`
3. Benchmark `eval` — damaged pass rate must not regress vs `manifest.last_eval_pass_rate`

Failed publish rolls back `active/` to the pre-publish snapshot.

## Rollback

```bash
py -m src.gearbox_analyst knowledge rollback --version v1
```

Snapshots the current `active/` before restoring the chosen version.

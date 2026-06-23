# Research corpus

## Folder lifecycle

| Location | Role |
|----------|------|
| `docs/research/inbox/` | **New** — drop `.md` or `.pdf` here; waiting for `knowledge compile` |
| `docs/research/staged/` | **Compiled** — moved here after successful LLM extraction; linked to a proposal awaiting `publish` |
| `docs/research/integrated/` | **Published** — moved here after `knowledge publish`; recorded in `knowledge/manifest.json` |
| `docs/research/base-documents/` | Seed markdown for bootstrap compile (NREL benchmark summary, etc.) |
| `docs/research/*.md` | Hand-authored RAG corpus for `--narrate --rag` (no JSON changes) |

Run `py -m src.gearbox_analyst knowledge status` to see counts in each folder.

Structured JSON (rules, weights, failure modes, graph, reasoning) lives in `knowledge/active/` and is updated only via **compile → review → publish**.

## Adding a new paper or standard

1. Add a source to `docs/research/inbox/` — either `my_standard.md` or a PDF (ISO reports, textbooks, etc.):

**Markdown example** (`my_standard.md`):

```markdown
# ISO 10816 severity bands for gearboxes
(source_ids: iso_10816_2016)
(type: standard)

## Proposed engineering facts
- Consider raising SER alert threshold for HSS scuffing when ...
- Bearing envelope peaks at BPFI indicate ...

## Bibliography
- title: ISO 10816-21
- year: 2015
- url: https://...
```

2. Compile all pending inbox files (proposes patches — does **not** change live knowledge):

```bash
py -m src.gearbox_analyst knowledge compile
```

For large PDFs or from-scratch knowledge bootstrap:

```bash
py -m src.gearbox_analyst knowledge reset-for-compile --yes
py -m src.gearbox_analyst knowledge compile --bootstrap-graph --full-document
```

Do **not** use `--limit N` unless you are debugging a single file. Successful extractions move from `inbox/` to `staged/{proposal_id}/`.

3. Review `knowledge/proposals/{id}/REVIEW.md`

4. Publish after approval:

```bash
py -m src.gearbox_analyst knowledge publish --proposal {id}
```

Requires `OLLAMA_API_KEY` in `.env` for compile (or local Ollama).

## Narration only (no JSON changes)

To add RAG context **without** changing hypothesis rules, copy markdown directly to `docs/research/` (skip inbox/compile). Use `--narrate --rag` on investigate.

The narrator indexes `docs/research/*.md` via `infrastructure/llm/research_index.py`.

## Current documents

| File | Purpose |
|------|---------|
| `base-documents/nrel_grc_gearbox_benchmark.md` | GRC dataset overview, IMS weak-signature note, scuffing indicators |
| `nrel_grc_gearbox_benchmark.md` | RAG corpus entry (if present at research root) |

Integrated PDFs (ISO 20816 series, envelope analysis, GridFM, etc.) are tracked in `knowledge/manifest.json` → `compiled_sources` / `research_inventory`.

See [KNOWLEDGE_VERSIONING.md](../architecture/KNOWLEDGE_VERSIONING.md) for versioning details.

# Research corpus (narration RAG only)

Markdown files in this folder are indexed for the **LLM narrator** — they provide optional background context when writing the executive summary. They are **not** used by the investigation planner or hypothesis rule engine.

## Adding papers

1. Add a `.md` file with a clear title (`# ...`) and `##` sections.
2. Optionally set front-matter `source_ids` in the first paragraph, e.g. `(source_ids: nrel_round_robin)`.
3. Re-run investigation with `--narrate --rag` to include retrieved excerpts.

Keep excerpts short and factual. The narrator is constrained to frozen case evidence; RAG chunks are supporting context only.

## Current documents

| File | Purpose |
|------|---------|
| `nrel_grc_gearbox_benchmark.md` | GRC dataset overview, IMS weak-signature note, trend guidance |

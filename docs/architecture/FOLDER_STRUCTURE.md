# Folder Structure

Industry-grade layout for the agentic vibration analyst application.

```
gear_box_analyst_poc/
├── knowledge/              # Domain knowledge (JSON)
├── data/                   # Vibration recordings (.mat)
├── reports/                # Generated reports
├── case_store/             # Persisted agent investigations
├── docs/
│   └── architecture/       # Design documents
├── scripts/
└── src/
    ├── __main__.py         # py -m src
    └── gearbox_analyst/    # Application package
        ├── __main__.py     # py -m src.gearbox_analyst
        ├── agent/          # Orchestration (loop, planner, policy)
        ├── tools/          # Agent tool registry
        ├── domain/         # Models, constants, case state
        ├── capabilities/   # Deterministic engines
        │   ├── signal_processing/
        │   ├── screening/
        │   ├── diagnostics/
        │   ├── reasoning/
        │   └── reports/
        ├── infrastructure/ # Loaders, LLM, persistence
        └── interfaces/
            └── cli/        # Unified app, agentic, deterministic
```

## Entry points

| Command | Description |
|---------|-------------|
| `py -m src.gearbox_analyst investigate …` | Agentic investigation |
| `py -m src.gearbox_analyst analyze …` | Deterministic pipeline report |
| `py -m src.gearbox_analyst build-baselines` | Compute healthy baselines |
| `py -m src` | Same as `src.gearbox_analyst` |

Agentic commands: `investigate`, `cases`, `tools`.  
All other commands route to the deterministic CLI.

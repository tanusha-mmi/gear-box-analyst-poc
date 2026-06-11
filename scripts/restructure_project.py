"""One-time restructure: industry-grade layout under src/gearbox_analyst/."""

from __future__ import annotations

import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
PKG = SRC / "gearbox_analyst"

# (old relative to src, new relative to gearbox_analyst)
MOVES: list[tuple[str, str]] = [
    ("core/types.py", "domain/models.py"),
    ("core/constants.py", "domain/constants.py"),
    ("analysis/time_domain.py", "capabilities/signal_processing/time_domain.py"),
    ("analysis/frequency.py", "capabilities/signal_processing/frequency.py"),
    ("analysis/physics.py", "capabilities/signal_processing/physics.py"),
    ("analysis/baseline_builder.py", "capabilities/signal_processing/baseline_builder.py"),
    ("analysis/__init__.py", "capabilities/signal_processing/__init__.py"),
    ("planner/screening.py", "capabilities/screening/screening.py"),
    ("planner/planner.py", "capabilities/diagnostics/execution.py"),
    ("reasoning/evidence.py", "capabilities/reasoning/evidence.py"),
    ("reasoning/hypotheses.py", "capabilities/reasoning/hypotheses.py"),
    ("reasoning/failure_knowledge.py", "capabilities/reasoning/failure_knowledge.py"),
    ("reasoning/__init__.py", "capabilities/reasoning/__init__.py"),
    ("reporting/report.py", "capabilities/reports/deterministic.py"),
    ("reporting/__init__.py", "capabilities/reports/__init__.py"),
    ("loaders/knowledge.py", "infrastructure/loaders/knowledge.py"),
    ("loaders/baseline_store.py", "infrastructure/loaders/baseline_store.py"),
    ("loaders/signal.py", "infrastructure/loaders/signal.py"),
    ("loaders/__init__.py", "infrastructure/loaders/__init__.py"),
    ("analyst/core/case.py", "domain/case.py"),
    ("analyst/core/serialization.py", "domain/serialization.py"),
    ("analyst/core/__init__.py", "domain/case_exports.py"),
    ("analyst/agent/orchestrator.py", "agent/orchestrator.py"),
    ("analyst/agent/planner.py", "agent/planner.py"),
    ("analyst/agent/policy.py", "agent/policy.py"),
    ("analyst/agent/__init__.py", "agent/__init__.py"),
    ("analyst/tools/registry.py", "tools/registry.py"),
    ("analyst/tools/implementations.py", "tools/implementations.py"),
    ("analyst/tools/schemas.py", "tools/schemas.py"),
    ("analyst/tools/__init__.py", "tools/__init__.py"),
    ("analyst/llm/client.py", "infrastructure/llm/client.py"),
    ("analyst/llm/__init__.py", "infrastructure/llm/__init__.py"),
    ("analyst/memory/store.py", "infrastructure/persistence/case_store.py"),
    ("analyst/memory/__init__.py", "infrastructure/persistence/__init__.py"),
    ("analyst/report/builder.py", "capabilities/reports/agentic.py"),
    ("pipeline.py", "interfaces/cli/deterministic.py"),
    ("analyst/__main__.py", "interfaces/cli/agentic.py"),
]

IMPORT_REPLACEMENTS: list[tuple[str, str]] = [
    (r"\bfrom src\.analyst\.core\.case\b", "from src.gearbox_analyst.domain.case"),
    (r"\bfrom src\.analyst\.core\.serialization\b", "from src.gearbox_analyst.domain.serialization"),
    (r"\bfrom src\.analyst\.core\b", "from src.gearbox_analyst.domain.case"),
    (r"\bfrom src\.analyst\.agent\b", "from src.gearbox_analyst.agent"),
    (r"\bfrom src\.analyst\.tools\b", "from src.gearbox_analyst.tools"),
    (r"\bfrom src\.analyst\.memory\b", "from src.gearbox_analyst.infrastructure.persistence"),
    (r"\bfrom src\.analyst\.memory\.store\b", "from src.gearbox_analyst.infrastructure.persistence.case_store"),
    (r"\bfrom src\.analyst\.report\.builder\b", "from src.gearbox_analyst.capabilities.reports.agentic"),
    (r"\bfrom src\.analyst\.report\b", "from src.gearbox_analyst.capabilities.reports.agentic"),
    (r"\bfrom src\.analyst\.llm\b", "from src.gearbox_analyst.infrastructure.llm"),
    (r"\bfrom src\.core\.types\b", "from src.gearbox_analyst.domain.models"),
    (r"\bfrom src\.core\.constants\b", "from src.gearbox_analyst.domain.constants"),
    (r"\bfrom src\.core\b", "from src.gearbox_analyst.domain"),
    (r"\bfrom src\.analysis\b", "from src.gearbox_analyst.capabilities.signal_processing"),
    (r"\bfrom src\.planner\.screening\b", "from src.gearbox_analyst.capabilities.screening.screening"),
    (r"\bfrom src\.planner\.planner\b", "from src.gearbox_analyst.capabilities.diagnostics.execution"),
    (r"\bfrom src\.planner\b", "from src.gearbox_analyst.capabilities.diagnostics"),
    (r"\bfrom src\.reasoning\b", "from src.gearbox_analyst.capabilities.reasoning"),
    (r"\bfrom src\.reporting\.report\b", "from src.gearbox_analyst.capabilities.reports.deterministic"),
    (r"\bfrom src\.reporting\b", "from src.gearbox_analyst.capabilities.reports"),
    (r"\bfrom src\.loaders\b", "from src.gearbox_analyst.infrastructure.loaders"),
    (r"\bfrom src\.pipeline\b", "from src.gearbox_analyst.interfaces.cli.deterministic"),
    (r"\bimport src\.pipeline\b", "import src.gearbox_analyst.interfaces.cli.deterministic"),
]

DOC_MOVES = [
    ("AGENTIC_ARCHITECTURE.md", "docs/architecture/AGENTIC.md"),
    ("SYSTEM_DESIGN.md", "docs/architecture/SYSTEM_DESIGN.md"),
    ("KNOWLEDGE_REQUIREMENTS.md", "docs/KNOWLEDGE_REQUIREMENTS.md"),
]


def apply_import_replacements(text: str) -> str:
    for pattern, repl in IMPORT_REPLACEMENTS:
        text = re.sub(pattern, repl, text)
    return text


def move_files() -> None:
    for old, new in MOVES:
        src_path = SRC / old
        dst_path = PKG / new
        if not src_path.exists():
            print(f"SKIP missing: {src_path}")
            continue
        dst_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(src_path), str(dst_path))
        print(f"MOVED {old} -> gearbox_analyst/{new}")


def patch_constants() -> None:
    path = PKG / "domain/constants.py"
    text = path.read_text(encoding="utf-8")
    text = text.replace("parents[2]", "parents[3]")
    path.write_text(text, encoding="utf-8")


def patch_all_py_under_pkg() -> None:
    for path in PKG.rglob("*.py"):
        text = path.read_text(encoding="utf-8")
        updated = apply_import_replacements(text)
        if updated != text:
            path.write_text(updated, encoding="utf-8")


def write_init_files() -> None:
    files = {
        PKG / "__init__.py": '"""Gearbox agentic vibration analyst application package."""\n\n__version__ = "1.0.0"\n',
        PKG / "__main__.py": '''"""Primary entry: py -m src.gearbox_analyst"""

import sys

from src.gearbox_analyst.interfaces.cli.agentic import main as agentic_main
from src.gearbox_analyst.interfaces.cli.deterministic import main as deterministic_main


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] == "legacy":
        return deterministic_main(argv[1:])
    return agentic_main(argv)


if __name__ == "__main__":
    raise SystemExit(main())
''',
        PKG / "interfaces/__init__.py": "",
        PKG / "interfaces/cli/__init__.py": "",
        PKG / "capabilities/__init__.py": '"""Deterministic domain capabilities (no LLM)."""\n',
        PKG / "capabilities/screening/__init__.py": '''from src.gearbox_analyst.capabilities.screening.screening import (
    ScreeningResult,
    SensorScreening,
    screen_recording,
)

__all__ = ["ScreeningResult", "SensorScreening", "screen_recording"]
''',
        PKG / "capabilities/diagnostics/__init__.py": '''from src.gearbox_analyst.capabilities.diagnostics.execution import (
    AnalysisPlan,
    PlannedAnalysis,
    build_analysis_plan,
    execute_analysis_plan,
    is_bearing_sensor,
    is_gear_mesh_sensor,
    run_analysis_tool,
)

__all__ = [
    "AnalysisPlan",
    "PlannedAnalysis",
    "build_analysis_plan",
    "execute_analysis_plan",
    "is_bearing_sensor",
    "is_gear_mesh_sensor",
    "run_analysis_tool",
]
''',
        PKG / "domain/__init__.py": '''"""Domain models and investigation case state."""

from src.gearbox_analyst.domain.constants import (
    BASELINES_PATH,
    DAMAGED_DATA_DIR,
    DATA_DIR,
    HEALTHY_DATA_DIR,
    HEALTHY_SPEED_IS_NOMINAL_RPM,
    KNOWLEDGE_DIR,
    NOMINAL_HSS_RPM,
    NOMINAL_MAIN_SHAFT_RPM,
    PROJECT_ROOT,
    REPORTS_DIR,
    SAMPLE_RATE_HZ,
    SENSOR_IDS,
)
from src.gearbox_analyst.domain.models import (
    AnalysisResult,
    Evidence,
    EvidenceStatus,
    GearboxCondition,
    Hypothesis,
    SignalBundle,
)
from src.gearbox_analyst.domain.case import (
    AgentAction,
    CaseState,
    InvestigationStatus,
    ToolCall,
    ToolResult,
)

__all__ = [
    "AgentAction",
    "AnalysisResult",
    "BASELINES_PATH",
    "CaseState",
    "DAMAGED_DATA_DIR",
    "DATA_DIR",
    "Evidence",
    "EvidenceStatus",
    "GearboxCondition",
    "HEALTHY_DATA_DIR",
    "HEALTHY_SPEED_IS_NOMINAL_RPM",
    "Hypothesis",
    "InvestigationStatus",
    "KNOWLEDGE_DIR",
    "NOMINAL_HSS_RPM",
    "NOMINAL_MAIN_SHAFT_RPM",
    "PROJECT_ROOT",
    "REPORTS_DIR",
    "SAMPLE_RATE_HZ",
    "SENSOR_IDS",
    "SignalBundle",
    "ToolCall",
    "ToolResult",
]
''',
        PKG / "infrastructure/__init__.py": '"""IO, persistence, and external service adapters."""\n',
        PKG / "tools/__init__.py": '''from src.gearbox_analyst.tools.registry import ToolRegistry, get_default_registry

__all__ = ["ToolRegistry", "get_default_registry"]
''',
    }
    # Fix case_exports - merge into domain __init__ already has case imports
    case_exports = PKG / "domain/case_exports.py"
    if case_exports.exists():
        case_exports.unlink()

    # Update capabilities/reports/__init__.py
    reports_init = PKG / "capabilities/reports/__init__.py"
    if reports_init.exists():
        reports_init.write_text(
            '''from src.gearbox_analyst.capabilities.reports.agentic import write_investigation_report
from src.gearbox_analyst.capabilities.reports.deterministic import (
    PipelineResult,
    analyze_and_report,
    run_pipeline,
)

__all__ = [
    "PipelineResult",
    "analyze_and_report",
    "run_pipeline",
    "write_investigation_report",
]
''',
            encoding="utf-8",
        )

    for path, content in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")


def write_backward_compat_shims() -> None:
    shims = {
        SRC / "__main__.py": '''"""Backward compat: py -m src -> deterministic CLI."""

from src.gearbox_analyst.interfaces.cli.deterministic import main

raise SystemExit(main())
''',
        SRC / "__init__.py": '''"""Backward compat namespace — prefer src.gearbox_analyst."""

__version__ = "1.0.0"
''',
        SRC / "analyst/__main__.py": '''"""Backward compat: py -m src.analyst -> agentic CLI."""

from src.gearbox_analyst.interfaces.cli.agentic import main

raise SystemExit(main())
''',
        SRC / "analyst/__init__.py": '''"""Backward compat — use src.gearbox_analyst.agent."""

from src.gearbox_analyst.agent import InvestigationOrchestrator, investigate

__version__ = "1.0.0"
''',
        SRC / "core/__init__.py": '''"""Deprecated: use src.gearbox_analyst.domain."""
from src.gearbox_analyst.domain import *  # noqa: F403
''',
        SRC / "core/types.py": '''"""Deprecated: use src.gearbox_analyst.domain.models."""
from src.gearbox_analyst.domain.models import *  # noqa: F403
''',
        SRC / "core/constants.py": '''"""Deprecated: use src.gearbox_analyst.domain.constants."""
from src.gearbox_analyst.domain.constants import *  # noqa: F403
''',
        SRC / "pipeline.py": '''"""Deprecated: use src.gearbox_analyst.interfaces.cli.deterministic."""
from src.gearbox_analyst.interfaces.cli.deterministic import *  # noqa: F403
from src.gearbox_analyst.interfaces.cli.deterministic import main
''',
        SRC / "planner/__init__.py": '''"""Deprecated: use src.gearbox_analyst.capabilities.diagnostics."""
from src.gearbox_analyst.capabilities.diagnostics import *  # noqa: F403
from src.gearbox_analyst.capabilities.screening import *  # noqa: F403
''',
        SRC / "planner/planner.py": '''"""Deprecated."""
from src.gearbox_analyst.capabilities.diagnostics.execution import *  # noqa: F403
''',
        SRC / "planner/screening.py": '''"""Deprecated."""
from src.gearbox_analyst.capabilities.screening.screening import *  # noqa: F403
''',
        SRC / "analysis/__init__.py": '''"""Deprecated."""
from src.gearbox_analyst.capabilities.signal_processing import *  # noqa: F403
''',
        SRC / "reasoning/__init__.py": '''"""Deprecated."""
from src.gearbox_analyst.capabilities.reasoning import *  # noqa: F403
''',
        SRC / "reporting/__init__.py": '''"""Deprecated."""
from src.gearbox_analyst.capabilities.reports import *  # noqa: F403
''',
        SRC / "loaders/__init__.py": '''"""Deprecated."""
from src.gearbox_analyst.infrastructure.loaders import *  # noqa: F403
''',
    }
    for path, content in shims.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    # Stub moved analysis modules
    for name in ("time_domain", "frequency", "physics", "baseline_builder"):
        p = SRC / "analysis" / f"{name}.py"
        p.write_text(
            f'"""Deprecated."""\n'
            f"from src.gearbox_analyst.capabilities.signal_processing.{name} import *  # noqa: F403\n",
            encoding="utf-8",
        )
    for name in ("evidence", "hypotheses", "failure_knowledge"):
        p = SRC / "reasoning" / f"{name}.py"
        p.write_text(
            f'"""Deprecated."""\n'
            f"from src.gearbox_analyst.capabilities.reasoning.{name} import *  # noqa: F403\n",
            encoding="utf-8",
        )
    for name in ("knowledge", "baseline_store", "signal"):
        p = SRC / "loaders" / f"{name}.py"
        p.write_text(
            f'"""Deprecated."""\n'
            f"from src.gearbox_analyst.infrastructure.loaders.{name} import *  # noqa: F403\n",
            encoding="utf-8",
        )
    (SRC / "reporting/report.py").write_text(
        '"""Deprecated."""\n'
        "from src.gearbox_analyst.capabilities.reports.deterministic import *  # noqa: F403\n",
        encoding="utf-8",
    )


def move_docs() -> None:
    for old, new in DOC_MOVES:
        src = ROOT / old
        dst = ROOT / new
        if src.exists():
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(src), str(dst))
            print(f"DOC {old} -> {new}")


def fix_agentic_cli_imports() -> None:
    path = PKG / "interfaces/cli/agentic.py"
    text = path.read_text(encoding="utf-8")
    text = apply_import_replacements(text)
    path.write_text(text, encoding="utf-8")

    path = PKG / "interfaces/cli/deterministic.py"
    text = path.read_text(encoding="utf-8")
    text = apply_import_replacements(text)
    path.write_text(text, encoding="utf-8")


def fix_orchestrator_imports() -> None:
    path = PKG / "agent/orchestrator.py"
    text = path.read_text(encoding="utf-8")
    text = text.replace(
        "from src.gearbox_analyst.infrastructure.persistence.case_store import CaseStore",
        "from src.gearbox_analyst.infrastructure.persistence import CaseStore",
    )
    text = text.replace(
        "from src.gearbox_analyst.capabilities.reports.agentic import write_investigation_report",
        "from src.gearbox_analyst.capabilities.reports.agentic import write_investigation_report",
    )
    path.write_text(text, encoding="utf-8")

    persist_init = PKG / "infrastructure/persistence/__init__.py"
    persist_init.write_text(
        "from src.gearbox_analyst.infrastructure.persistence.case_store import CaseStore\n\n"
        "__all__ = ['CaseStore']\n",
        encoding="utf-8",
    )


def cleanup_empty_dirs() -> None:
    for rel in (
        "analyst/agent",
        "analyst/core",
        "analyst/tools",
        "analyst/llm",
        "analyst/memory",
        "analyst/report",
    ):
        d = SRC / rel
        if d.exists():
            shutil.rmtree(d, ignore_errors=True)


def write_structure_doc() -> None:
    doc = ROOT / "docs" / "architecture" / "FOLDER_STRUCTURE.md"
    doc.write_text(
        """# Folder Structure

Industry-grade layout for the agentic vibration analyst application.

```
gear_box_analyst_poc/
├── knowledge/              # Domain knowledge (JSON)
├── data/                   # Vibration recordings (.mat)
├── reports/                # Generated reports
├── case_store/             # Persisted investigations
├── docs/
│   └── architecture/       # System design documents
├── scripts/
└── src/
    ├── gearbox_analyst/    # Primary application package
    │   ├── agent/          # Orchestration (loop, planner, policy)
    │   ├── tools/          # Agent tool registry
    │   ├── domain/         # Models, constants, case state
    │   ├── capabilities/   # Deterministic engines
    │   │   ├── signal_processing/
    │   │   ├── screening/
    │   │   ├── diagnostics/
    │   │   ├── reasoning/
    │   │   └── reports/
    │   ├── infrastructure/ # Loaders, LLM, persistence
    │   └── interfaces/     # CLI (agentic + deterministic)
    └── [legacy shims]      # src.core, src.planner, … re-exports
```

## Entry points

| Command | Layer |
|---------|-------|
| `py -m src.gearbox_analyst investigate …` | Agentic (primary) |
| `py -m src.analyst investigate …` | Shim → agentic |
| `py -m src analyze …` | Shim → deterministic CLI |
""",
        encoding="utf-8",
    )


def main() -> None:
    PKG.mkdir(parents=True, exist_ok=True)
    move_files()
    patch_constants()
    patch_all_py_under_pkg()
    write_init_files()
    fix_agentic_cli_imports()
    fix_orchestrator_imports()
    write_backward_compat_shims()
    cleanup_empty_dirs()
    move_docs()
    write_structure_doc()
    print("Restructure complete.")


if __name__ == "__main__":
    main()

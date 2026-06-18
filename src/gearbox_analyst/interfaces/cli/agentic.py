"""Agentic CLI commands: investigate, cases, tools."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from src.gearbox_analyst.agent.orchestrator import InvestigationOrchestrator
from src.gearbox_analyst.infrastructure.persistence import CaseStore
from src.gearbox_analyst.domain.constants import (
    DAMAGED_DATA_DIR,
    PROJECT_ROOT,
    REPORTS_DIR,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Agentic AI vibration analyst for NREL GRC gearbox",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    inv = sub.add_parser("investigate", help="Run agentic investigation on a .mat file")
    inv.add_argument("mat_file", type=Path)
    inv.add_argument(
        "--planner",
        choices=("heuristic", "llm"),
        default="heuristic",
        help="Planner mode (llm requires OLLAMA_API_KEY or local Ollama)",
    )
    inv.add_argument(
        "--output",
        type=Path,
        default=REPORTS_DIR,
        help="Report output directory",
    )
    inv.add_argument(
        "--focus",
        nargs="*",
        metavar="SENSOR",
        help="Limit deep-dive to sensors e.g. AN9 AN7",
    )
    inv.add_argument("--max-steps", type=int, default=22)
    inv.add_argument(
        "--narrate",
        action="store_true",
        help="LLM prose executive summary (requires Ollama; falls back to template)",
    )
    inv.add_argument(
        "--rag",
        action="store_true",
        help="Include docs/research/ excerpts when narrating",
    )
    inv.add_argument(
        "--trace",
        action="store_true",
        help="Emit structured JSON investigation logs to stderr",
    )

    batch = sub.add_parser(
        "investigate-batch",
        help="Run agentic investigation on all .mat files in a directory",
    )
    batch.add_argument(
        "directory",
        type=Path,
        nargs="?",
        default=DAMAGED_DATA_DIR,
        help="Folder of .mat files (default: data/Damaged)",
    )
    batch.add_argument("--planner", choices=("heuristic", "llm"), default="heuristic")
    batch.add_argument("--output", type=Path, default=REPORTS_DIR)
    batch.add_argument("--max-steps", type=int, default=22)
    batch.add_argument("--narrate", action="store_true")
    batch.add_argument("--rag", action="store_true")
    batch.add_argument("--trace", action="store_true")
    batch.add_argument(
        "--persist-cases",
        action="store_true",
        help="Save each case to case_store/ (default: off for batch)",
    )
    batch.add_argument(
        "--glob",
        default="*.mat",
        help="Filename pattern within directory (default: *.mat)",
    )

    pg = sub.add_parser(
        "planner-gate",
        help="Run LLM vs heuristic regression gate → reports/planner_gate.json",
    )
    pg.add_argument(
        "--output",
        type=Path,
        default=REPORTS_DIR / "planner_gate.json",
    )

    cases = sub.add_parser("cases", help="List persisted investigations")
    cases_sub = cases.add_subparsers(dest="cases_cmd", required=True)
    cases_sub.add_parser("list", help="List case_store JSON files")

    sub.add_parser("tools", help="List available agent tools")

    ev = sub.add_parser(
        "eval",
        help="Run agentic benchmark eval (D1–D10, H1–H10) → eval_results.json",
    )
    ev.add_argument(
        "--planner",
        choices=("heuristic", "llm"),
        default="heuristic",
    )
    ev.add_argument(
        "--output",
        type=Path,
        default=REPORTS_DIR / "eval_results.json",
        help="Scorecard JSON path",
    )
    ev.add_argument(
        "--write-reports",
        action="store_true",
        help="Also write agentic markdown reports during eval",
    )
    ev.add_argument(
        "--reports-dir",
        type=Path,
        default=REPORTS_DIR,
    )
    ev.add_argument(
        "--persist-cases",
        action="store_true",
        help="Save each investigation to case_store/",
    )

    return parser


def _enable_trace(flag: bool) -> None:
    if not flag:
        return
    import os

    from src.gearbox_analyst.infrastructure.observability.trace import (
        configure_investigation_logging,
    )

    os.environ["ANALYST_TRACE"] = "1"
    configure_investigation_logging(enabled=True)


def cmd_investigate(args: argparse.Namespace) -> int:
    _enable_trace(getattr(args, "trace", False))
    mat = args.mat_file
    if not mat.is_absolute():
        mat = PROJECT_ROOT / mat
    if not mat.exists():
        print(f"File not found: {mat}", file=sys.stderr)
        return 1

    orch = InvestigationOrchestrator()
    case = orch.investigate(
        mat,
        planner_mode=args.planner,
        output_dir=args.output,
        focus_sensors=args.focus,
        max_steps=args.max_steps,
        narrate=args.narrate,
        use_rag=args.rag,
    )

    print(f"Case ID:     {case.case_id}")
    print(f"Status:      {case.status.value}")
    print(f"Steps:       {case.step_count}")
    if case.hypotheses:
        top = case.hypotheses[0]
        print(f"Top finding: {top.failure_mode_name} @ {top.component} (score {top.score:.2f})")
    if case.report_path:
        print(f"Report:      {case.report_path}")
    print(f"Case store:  case_store/{case.case_id}.json")
    return 0 if case.status.value in ("concluded", "escalated") else 1


def cmd_investigate_batch(args: argparse.Namespace) -> int:
    _enable_trace(args.trace)
    directory = args.directory
    if not directory.is_absolute():
        directory = PROJECT_ROOT / directory
    if not directory.is_dir():
        print(f"Directory not found: {directory}", file=sys.stderr)
        return 1

    recordings = sorted(directory.glob(args.glob))
    if not recordings:
        print(f"No files matching {args.glob} in {directory}", file=sys.stderr)
        return 1

    orch = InvestigationOrchestrator()
    failed = 0
    print(f"Batch investigate: {len(recordings)} file(s) in {directory}")
    print(f"{'Recording':<12} {'Status':<12} {'Steps':<6} Top finding")
    print("-" * 72)

    for mat in recordings:
        case = orch.investigate(
            mat,
            planner_mode=args.planner,
            output_dir=args.output,
            max_steps=args.max_steps,
            persist=args.persist_cases,
            narrate=args.narrate,
            use_rag=args.rag,
        )
        top = case.hypotheses[0] if case.hypotheses else None
        finding = (
            f"{top.failure_mode_name} @ {top.component} ({top.score:.2f})"
            if top
            else "—"
        )
        ok = case.status.value in ("concluded", "escalated")
        if not ok:
            failed += 1
        print(
            f"{mat.stem:<12} {case.status.value:<12} {case.step_count:<6} {finding}"
        )

    print("-" * 72)
    print(f"Done: {len(recordings) - failed}/{len(recordings)} succeeded")
    return 1 if failed else 0


def cmd_cases_list() -> int:
    store = CaseStore()
    rows = store.list_cases()
    if not rows:
        print("No cases in case_store/")
        return 0
    print(f"{'Case ID':<38} {'Status':<14} Recording")
    print("-" * 80)
    for row in rows:
        rec = Path(row["recording"]).name
        print(f"{row['case_id']:<38} {row['status']:<14} {rec}")
    return 0


def cmd_planner_gate(args: argparse.Namespace) -> int:
    from src.gearbox_analyst.capabilities.evaluation.planner_gate import run_planner_gate

    result = run_planner_gate(output_path=args.output)
    print(f"Planner gate: {result.status}")
    if result.heuristic_summary:
        h = result.heuristic_summary
        print(f"  Heuristic damaged pass: {h.get('damaged_pass_rate', 0):.0%}")
    if result.llm_summary:
        llm = result.llm_summary
        print(f"  LLM damaged pass:       {llm.get('damaged_pass_rate', 0):.0%}")
        print(f"  LLM failure mode hits:  {llm.get('failure_mode_hit_rate', 0):.0%}")
    for note in result.notes:
        print(f"  {note}")
    print(f"  Gate file: {args.output}")
    return 0 if result.passed or result.status == "skipped" else 1


def cmd_eval(args: argparse.Namespace) -> int:
    from src.gearbox_analyst.capabilities.evaluation import run_benchmark_eval

    scorecard = run_benchmark_eval(
        planner_mode=args.planner,
        output_json=args.output,
        write_reports=args.write_reports,
        reports_dir=args.reports_dir,
        persist_cases=args.persist_cases,
    )
    summary = scorecard.summary
    print("Benchmark evaluation complete")
    print(f"  Recordings:          {summary.get('total_recordings')}")
    print(f"  Damaged pass rate:   {summary.get('damaged_pass_rate', 0):.0%}")
    print(f"  Healthy pass rate:   {summary.get('healthy_pass_rate', 0):.0%}")
    print(f"  Failure mode hits:   {summary.get('failure_mode_hit_rate', 0):.0%}")
    print(f"  Component hits:      {summary.get('component_hit_rate', 0):.0%}")
    print(f"  Mean evidence cover: {summary.get('mean_evidence_coverage', 0):.0%}")
    print(f"  Scorecard:           {args.output}")
    return 0


def cmd_tools() -> int:
    from src.gearbox_analyst.tools.registry import get_default_registry

    reg = get_default_registry()
    for name in reg.list_tools():
        defn = next(d for d in reg.definitions if d.name == name)
        print(f"  {name}: {defn.description}")
    return 0


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "investigate":
        return cmd_investigate(args)
    if args.command == "investigate-batch":
        return cmd_investigate_batch(args)
    if args.command == "cases":
        if args.cases_cmd == "list":
            return cmd_cases_list()
    if args.command == "tools":
        return cmd_tools()
    if args.command == "eval":
        return cmd_eval(args)
    if args.command == "planner-gate":
        return cmd_planner_gate(args)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

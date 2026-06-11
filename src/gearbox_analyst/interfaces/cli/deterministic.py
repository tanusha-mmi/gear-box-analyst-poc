"""CLI entry point — orchestrates the full analyst pipeline (stubs until later todos)."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from src.gearbox_analyst.domain.constants import PROJECT_ROOT


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="NREL GRC gearbox vibration analyst POC (Phase 1)",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    build = sub.add_parser(
        "build-baselines",
        help="Compute healthy baselines from data/Healthy (H1–H10)",
    )
    build.add_argument(
        "--healthy-dir",
        type=Path,
        default=PROJECT_ROOT / "data" / "Healthy",
    )

    analyze = sub.add_parser(
        "analyze",
        help="Run full pipeline and write markdown report",
    )
    analyze.add_argument("mat_file", type=Path)
    analyze.add_argument(
        "--output",
        type=Path,
        default=PROJECT_ROOT / "reports",
    )

    dev = sub.add_parser("dev", help="Development and verification commands")
    dev_sub = dev.add_subparsers(dest="dev_cmd", required=True)

    dev_sub.add_parser(
        "scaffold-check",
        help="Verify package layout and print project paths",
    )

    load_test = dev_sub.add_parser(
        "load-test",
        help="Load knowledge + sample .mat files",
    )
    load_test.add_argument(
        "--healthy",
        type=Path,
        default=PROJECT_ROOT / "data" / "Healthy" / "H1.mat",
    )
    load_test.add_argument(
        "--damaged",
        type=Path,
        default=PROJECT_ROOT / "data" / "Damaged" / "D1.mat",
    )

    analysis_test = dev_sub.add_parser(
        "analysis-test",
        help="Run analysis tools on one .mat file",
    )
    analysis_test.add_argument(
        "mat_file",
        type=Path,
        nargs="?",
        default=PROJECT_ROOT / "data" / "Healthy" / "H1.mat",
    )

    planner_test = dev_sub.add_parser(
        "planner-test",
        help="Screen a recording and show the analysis plan",
    )
    planner_test.add_argument(
        "mat_file",
        type=Path,
        nargs="?",
        default=PROJECT_ROOT / "data" / "Damaged" / "D1.mat",
    )
    planner_test.add_argument(
        "--execute",
        action="store_true",
        help="Run planned deep-dive tools after screening",
    )

    reasoning_test = dev_sub.add_parser(
        "reasoning-test",
        help="Screen, analyze, and rank failure hypotheses",
    )
    reasoning_test.add_argument(
        "mat_file",
        type=Path,
        nargs="?",
        default=PROJECT_ROOT / "data" / "Damaged" / "D1.mat",
    )

    return parser


def cmd_scaffold_check() -> int:
    """Confirm scaffold paths exist — used after todo #2."""
    from src.gearbox_analyst.domain.constants import (
        DAMAGED_DATA_DIR,
        HEALTHY_DATA_DIR,
        KNOWLEDGE_DIR,
        SENSOR_IDS,
    )

    pkg = PROJECT_ROOT / "src" / "gearbox_analyst"
    checks = [
        ("knowledge/", KNOWLEDGE_DIR.is_dir()),
        ("data/Healthy/", HEALTHY_DATA_DIR.is_dir()),
        ("data/Damaged/", DAMAGED_DATA_DIR.is_dir()),
        ("src/gearbox_analyst/agent/", (pkg / "agent").is_dir()),
        ("src/gearbox_analyst/tools/", (pkg / "tools").is_dir()),
        ("src/gearbox_analyst/capabilities/", (pkg / "capabilities").is_dir()),
        ("src/gearbox_analyst/infrastructure/", (pkg / "infrastructure").is_dir()),
        ("src/gearbox_analyst/interfaces/", (pkg / "interfaces").is_dir()),
    ]

    print("Gearbox Analyst POC — scaffold check")
    print(f"Project root: {PROJECT_ROOT}")
    print(f"Sensors: {', '.join(SENSOR_IDS)}")
    print()

    ok = True
    for label, passed in checks:
        status = "OK" if passed else "MISSING"
        print(f"  [{status}] {label}")
        ok = ok and passed

    if not ok:
        print("\nSome paths are missing.")
        return 1

    print("\nScaffold ready.")
    return 0


def cmd_load_test(healthy: Path, damaged: Path) -> int:
    """Exercise loaders/knowledge, signal, and baseline_store."""
    import numpy as np

    from src.gearbox_analyst.infrastructure.loaders import load_baselines, load_knowledge, load_mat_signal

    print("Gearbox Analyst POC — loader test (todo #3)")
    print()

    knowledge = load_knowledge()
    print(f"Knowledge files loaded: {knowledge.loaded_file_count}")
    print(f"  HSS GMF (high_speed_stage): {knowledge.get_gmf_hz('high_speed_stage'):.2f} Hz")
    print(f"  Planetary GMF: {knowledge.get_gmf_hz('planetary_stage'):.2f} Hz")
    print(f"  AN9 bearings: {knowledge.get_bearings_for_sensor('AN9')}")
    print()

    baselines = load_baselines()
    print(f"Baselines status: {baselines.status}")
    print(f"  Populated: {baselines.is_populated()}")
    print(f"  Alarm multiplier: {baselines.get_thresholds()['alarm_multiplier']}")
    print()

    for label, path in [("Healthy", healthy), ("Damaged", damaged)]:
        bundle = load_mat_signal(path, knowledge=knowledge)
        an3 = bundle.sensors["AN3"]
        rms = float(np.sqrt(np.mean(an3**2)))
        print(f"{label}: {path.name}")
        print(f"  condition={bundle.condition.value}, hss_rpm={bundle.hss_rpm:.2f}")
        print(f"  duration={bundle.duration_seconds:.1f}s, AN3 RMS={rms:.4f} m/s^2")
        gmfs = knowledge.get_gmf_for_sensor("AN7", bundle.hss_rpm)
        print(f"  AN7 GMF targets: {gmfs}")
    print()

    print("Loaders OK.")
    return 0


def cmd_build_baselines(healthy_dir: Path) -> int:
    """Process H1–H10 and write median metrics to baselines.json."""
    from src.gearbox_analyst.capabilities.signal_processing.baseline_builder import build_baselines_from_healthy_dir
    from src.gearbox_analyst.infrastructure.loaders import load_baselines

    print("Gearbox Analyst POC — build baselines (todo #4)")
    print(f"Healthy dir: {healthy_dir}")
    print()

    try:
        store = build_baselines_from_healthy_dir(healthy_dir=healthy_dir)
    except FileNotFoundError as exc:
        print(f"ERROR: {exc}")
        return 1

    print(f"Status: {store.status}")
    print(f"Populated: {store.is_populated()}")
    print(f"Written to: {store.path}")
    print()

    for sensor_id in ("AN3", "AN5", "AN7", "AN9"):
        rms = store.get_metric(sensor_id, "time_domain", "rms")
        print(f"  {sensor_id} RMS baseline: {rms:.4f} m/s^2" if rms else f"  {sensor_id}: missing")

    print("\nBaselines ready for screening (todo #5).")
    return 0


def cmd_analysis_test(mat_file: Path) -> int:
    """Exercise analysis tools on a single recording."""
    from src.gearbox_analyst.capabilities.signal_processing.baseline_builder import analyze_recording
    from src.gearbox_analyst.infrastructure.loaders import load_knowledge, load_mat_signal

    print("Gearbox Analyst POC — analysis test (todo #4)")
    print(f"File: {mat_file}")
    print()

    knowledge = load_knowledge()
    bundle = load_mat_signal(mat_file, knowledge=knowledge)
    results = analyze_recording(bundle, knowledge=knowledge)

    print(f"condition={bundle.condition.value}, hss_rpm={bundle.hss_rpm:.2f}")
    print()
    for sensor_id in ("AN3", "AN5", "AN7", "AN9"):
        td = results[sensor_id].get("time_domain", {})
        print(f"{sensor_id}: RMS={td.get('rms', 0):.4f}, kurtosis={td.get('kurtosis', 0):.2f}")
        if "spectral_bands" in results[sensor_id]:
            for key, val in results[sensor_id]["spectral_bands"].items():
                print(f"  {key}: {val:.4f}")
        if "bearing_envelope" in results[sensor_id]:
            peaks = results[sensor_id]["bearing_envelope"]
            top = sorted(peaks.items(), key=lambda kv: kv[1], reverse=True)[:2]
            print(f"  bearing peaks: {', '.join(f'{k}={v:.4f}' for k, v in top)}")

    print("\nAnalysis tools OK.")
    return 0


def cmd_planner_test(mat_file: Path, execute: bool) -> int:
    """Exercise screening + planner on one recording."""
    from src.gearbox_analyst.domain.models import EvidenceStatus
    from src.gearbox_analyst.infrastructure.loaders import load_baselines, load_knowledge, load_mat_signal
    from src.gearbox_analyst.capabilities.diagnostics import build_analysis_plan, execute_analysis_plan, screen_recording

    print("Gearbox Analyst POC — planner test (todo #5)")
    print(f"File: {mat_file}")
    print()

    knowledge = load_knowledge()
    baselines = load_baselines()
    bundle = load_mat_signal(mat_file, knowledge=knowledge)

    screening = screen_recording(bundle, baselines, knowledge)
    plan = build_analysis_plan(screening, knowledge)

    print(f"condition={bundle.condition.value}, hss_rpm={bundle.hss_rpm:.2f}")
    print()
    print("Screening (RMS vs baseline):")
    for sensor_id, row in screening.sensors.items():
        if row.status == EvidenceStatus.NORMAL:
            continue
        ratio = f"{row.ratio_to_baseline:.2f}x" if row.ratio_to_baseline else "n/a"
        print(
            f"  [{row.status.value.upper():5}] {sensor_id}: "
            f"RMS={row.rms:.4f} (baseline {row.baseline_rms:.4f}, {ratio})"
        )

    normal_count = sum(
        1 for row in screening.sensors.values()
        if row.status == EvidenceStatus.NORMAL
    )
    print(f"  ... {normal_count} sensor(s) normal")
    print()
    print(f"Alarm sensors: {', '.join(screening.alarm_sensors) or '(none)'}")
    print(f"Alert sensors: {', '.join(screening.alert_sensors) or '(none)'}")
    print()
    print(f"Planned deep-dive runs: {len(plan.unique_pairs())}")
    for item in plan.unique_pairs():
        print(f"  {item.sensor_id}: {item.tool_id} ({item.trigger})")

    if execute and plan.unique_pairs():
        print()
        print("Executing plan...")
        results = execute_analysis_plan(bundle, plan, knowledge)
        for res in results:
            metric_preview = ", ".join(
                f"{k}={v:.4f}" for k, v in list(res.metrics.items())[:3]
            )
            print(f"  {res.sensor_id}/{res.tool_id}: {metric_preview}")

    print("\nPlanner OK. Next: reasoning engine (todo #6).")
    return 0


def cmd_reasoning_test(mat_file: Path) -> int:
    """End-to-end screening → analysis → evidence → hypotheses."""
    from src.gearbox_analyst.infrastructure.loaders import load_baselines, load_knowledge, load_mat_signal
    from src.gearbox_analyst.capabilities.diagnostics import build_analysis_plan, execute_analysis_plan, screen_recording
    from src.gearbox_analyst.capabilities.reasoning import collect_evidence, evaluate_hypotheses

    print("Gearbox Analyst POC — reasoning test (todo #6)")
    print(f"File: {mat_file}")
    print()

    knowledge = load_knowledge()
    baselines = load_baselines()
    bundle = load_mat_signal(mat_file, knowledge=knowledge)

    screening = screen_recording(bundle, baselines, knowledge)
    plan = build_analysis_plan(screening, knowledge)
    analysis_results = execute_analysis_plan(bundle, plan, knowledge)
    evidence = collect_evidence(
        screening, analysis_results, baselines, knowledge, bundle=bundle
    )
    hypotheses = evaluate_hypotheses(evidence, knowledge, screening)

    print(f"condition={bundle.condition.value}, hss_rpm={bundle.hss_rpm:.2f}")
    print(f"Evidence items: {len(evidence.items)}")
    print()

    elevated = [
        item for item in evidence.items
        if item.evidence.status.value in ("alert", "alarm")
    ]
    print(f"Elevated evidence ({len(elevated)}):")
    for item in elevated[:12]:
        ev = item.evidence
        print(
            f"  {item.evidence_id} {ev.sensor_id}/{ev.metric}="
            f"{ev.value:.4f} [{ev.status.value}]"
        )
    if len(elevated) > 12:
        print(f"  ... and {len(elevated) - 12} more")
    print()

    if not hypotheses:
        print("No hypotheses matched.")
    else:
        print(f"Ranked hypotheses ({len(hypotheses)}):")
        for index, hyp in enumerate(hypotheses[:8], start=1):
            print(
                f"  {index}. {hyp.failure_mode_name} @ {hyp.component} "
                f"[{hyp.confidence}, score={hyp.score:.2f}]"
            )
            print(f"     evidence: {', '.join(hyp.evidence_ids) or '(none)'}")
            if hyp.recommended_actions:
                print(f"     action: {hyp.recommended_actions[0]}")

    print("\nReasoning OK. Next: report generator (todo #7).")
    return 0


def cmd_analyze(mat_file: Path, output_dir: Path) -> int:
    """Run full analyst pipeline and write markdown report."""
    from src.gearbox_analyst.capabilities.reports import analyze_and_report

    print("Gearbox Analyst POC — analyze (todo #7)")
    print(f"File: {mat_file}")
    print(f"Output dir: {output_dir}")
    print()

    if not mat_file.exists():
        print(f"ERROR: File not found: {mat_file}")
        return 1

    try:
        result, report_path = analyze_and_report(mat_file, output_dir=output_dir)
    except ValueError as exc:
        print(f"ERROR: {exc}")
        return 1

    print(f"condition={result.bundle.condition.value}, hss_rpm={result.bundle.hss_rpm:.2f}")
    print(f"Alarm sensors: {', '.join(result.screening.alarm_sensors) or '(none)'}")
    print(f"Evidence items: {len(result.evidence.items)}")
    print(f"Hypotheses: {len(result.hypotheses)}")
    if result.hypotheses:
        top = result.hypotheses[0]
        print(
            f"Top hypothesis: {top.failure_mode_name} @ {top.component} "
            f"[{top.confidence}, score={top.score:.2f}]"
        )
    print()
    print(f"Report written: {report_path}")
    print("\nPhase 1 vertical slice complete.")
    return 0


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    if args.command == "build-baselines":
        return cmd_build_baselines(args.healthy_dir)

    if args.command == "dev":
        if args.dev_cmd == "scaffold-check":
            return cmd_scaffold_check()
        if args.dev_cmd == "load-test":
            return cmd_load_test(args.healthy, args.damaged)
        if args.dev_cmd == "analysis-test":
            return cmd_analysis_test(args.mat_file)
        if args.dev_cmd == "planner-test":
            return cmd_planner_test(args.mat_file, args.execute)
        if args.dev_cmd == "reasoning-test":
            return cmd_reasoning_test(args.mat_file)

    if args.command == "analyze":
        return cmd_analyze(args.mat_file, args.output)

    return 1


if __name__ == "__main__":
    sys.exit(main())

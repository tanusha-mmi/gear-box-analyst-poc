"""Generate CODEBASE_COMPLETE_GUIDE.pdf - full project documentation."""

from __future__ import annotations

import textwrap
from datetime import date
from pathlib import Path

from fpdf import FPDF

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUT_PDF = PROJECT_ROOT / "reports" / "CODEBASE_COMPLETE_GUIDE.pdf"

_REPLACEMENTS = {
    "\u2014": "-",
    "\u2013": "-",
    "\u2192": "->",
    "\u2018": "'",
    "\u2019": "'",
    "\u201c": '"',
    "\u201d": '"',
}


def _ascii_safe(text: str) -> str:
    for old, new in _REPLACEMENTS.items():
        text = text.replace(old, new)
    return text.encode("ascii", errors="replace").decode("ascii")


class GuidePDF(FPDF):
    def header(self) -> None:
        self.set_font("Helvetica", "I", 8)
        self.cell(0, 8, "Gearbox Analyst POC - Complete Codebase Guide", align="C", new_x="LMARGIN", new_y="NEXT")
        self.ln(2)

    def footer(self) -> None:
        self.set_y(-12)
        self.set_font("Helvetica", "I", 8)
        self.cell(0, 8, f"Page {self.page_no()}", align="C")

    def section_title(self, title: str, level: int = 1) -> None:
        if self.get_y() > 250:
            self.add_page()
        sizes = {1: 16, 2: 13, 3: 11}
        self.set_font("Helvetica", "B", sizes.get(level, 10))
        self.multi_cell(0, 7, _ascii_safe(title))
        self.ln(2)

    def body(self, text: str) -> None:
        self.set_font("Helvetica", "", 9)
        for paragraph in text.strip().split("\n\n"):
            if not paragraph.strip():
                continue
            self.multi_cell(0, 4.5, _ascii_safe(paragraph.strip()))
            self.ln(2)
            if self.get_y() > 270:
                self.add_page()

    def code_block(self, text: str) -> None:
        self.set_font("Courier", "", 7)
        for line in text.splitlines():
            if self.get_y() > 275:
                self.add_page()
                self.set_font("Courier", "", 7)
            wrapped = textwrap.wrap(_ascii_safe(line), width=105) or [""]
            for part in wrapped:
                self.cell(0, 3.5, part, new_x="LMARGIN", new_y="NEXT")
        self.ln(2)
        self.set_font("Helvetica", "", 9)


def annotate_py_file(rel_path: str, annotations: list[tuple[int, str]]) -> str:
    path = PROJECT_ROOT / rel_path
    lines = path.read_text(encoding="utf-8").splitlines()
    out = [f"FILE: {rel_path} ({len(lines)} lines)\n"]
    ann_map = dict(annotations)
    for i, line in enumerate(lines, start=1):
        note = ann_map.get(i, "")
        out.append(f"L{i:03d}: {line}")
        if note:
            out.append(f"     >> {note}")
    return "\n".join(out)


def build_sections() -> list[tuple[str, str]]:
    sections: list[tuple[str, str]] = []

    sections.append(("1. PROJECT OVERVIEW", """
The Gearbox Analyst POC is a Phase 1 rule-based vibration analysis pipeline for the NREL GRC
Wind Turbine Gearbox benchmark dataset. It mimics a human vibration analyst workflow:
load signals, compare to healthy baselines, detect abnormalities, map to components, generate
failure hypotheses, and produce an explainable report.

Current implementation status (as of this guide):
- COMPLETE: Project scaffold, knowledge base (12 JSON files), data loaders, shared types, CLI stubs
- NOT YET IMPLEMENTED: src/analysis/, src/planner/, src/reasoning/, src/reporting/ (package stubs only)
- NOT YET IMPLEMENTED: build-baselines and analyze CLI commands
- baselines.json is a TEMPLATE with null values pending healthy .mat processing

Target architecture (from SYSTEM_DESIGN.md):
Signal Loader -> Screening Agent -> Analysis Planner -> Analysis Tools -> Evidence Engine ->
Failure Knowledge Engine -> Reasoning Engine -> Report Generator

Phased roadmap: Phase 1 rule-based, Phase 2 LLM-assisted, Phase 3 physics-informed,
Phase 4 full agentic workflow.

Inputs: MATLAB .mat files with accelerometer channels AN3-AN10 (40 kHz, 60 seconds).
Outputs: Professional gearbox analysis report (health, evidence, components, hypotheses, actions).

Repository layout:
  gear_box_analyst_poc/
    knowledge/     Engineering reference JSON (gearbox, sensors, failures, frequencies)
    src/           Python pipeline (loaders complete; analysis/reasoning/reporting stubs)
    data/          NREL .mat files (gitignored — Healthy/ and Damaged/)
    reports/       Generated reports (gitignored)
    scripts/       Utility scripts including this PDF generator
    requirements.txt, SYSTEM_DESIGN.md, KNOWLEDGE_REQUIREMENTS.md
"""))

    sections.append(("2. ROOT CONFIGURATION FILES", """
2.1 requirements.txt (2 lines)
  Line 1: numpy>=1.24 — Numerical arrays for vibration waveforms and RMS/FFT math.
  Line 2: scipy>=1.10 — scipy.io.loadmat for reading NREL MATLAB files.

2.2 .gitignore (18 lines)
  Ignores data/ (large binary .mat files), reports/ (generated output), Python caches
  (__pycache__, *.pyc, venv), .env secrets, and IDE folders (.idea, .vscode).

2.3 SYSTEM_DESIGN.md (88 lines)
  High-level product spec: goal, inputs (AN3-AN10), outputs (analyst report fields),
  pipeline architecture diagram, and four development phases.

2.4 KNOWLEDGE_REQUIREMENTS.md (58 lines)
  Checklist of knowledge the system needs: sensor metadata, gearbox stages/ratios,
  failure mode definitions (name, symptoms, vibration indicators, actions), and baselines.
"""))

    # Python source — line by line
    py_annotations: dict[str, list[tuple[int, str]]] = {
        "src/__init__.py": [
            (1, "Module docstring: identifies package as Phase 1 rule-based pipeline."),
            (3, "Package version string exposed as src.__version__."),
        ],
        "src/__main__.py": [
            (1, "Docstring: enables `py -m src` entry point."),
            (3, "Import main() from pipeline module."),
            (5, "Raise SystemExit so process exit code matches main() return value."),
        ],
        "src/pipeline.py": [
            (1, "Module docstring: CLI orchestrates full analyst pipeline."),
            (3, "from __future__ import annotations — forward-compatible type hints."),
            (5, "argparse — command-line subcommand parsing."),
            (6, "sys — exit codes."),
            (7, "Path — filesystem paths for .mat files and output dirs."),
            (9, "PROJECT_ROOT — repo root from constants."),
            (12, "build_parser() — constructs ArgumentParser with subcommands."),
            (13, "(14) Root parser description for NREL GRC POC."),
            (16, "Subparsers required — user must pick a command."),
            (18, "(21) scaffold-check — verify directory layout exists."),
            (23, "(36) load-test — exercise knowledge/signal/baseline loaders."),
            (27, "(31) --healthy default H1.mat under data/Healthy."),
            (32, "(36) --damaged default D1.mat under data/Damaged."),
            (38, "(46) build-baselines — stub for future baseline_builder."),
            (48, "(57) analyze — stub for future full analysis + report."),
            (62, "cmd_scaffold_check — prints OK/MISSING for each expected path."),
            (64, "(69) Lazy imports of path constants and SENSOR_IDS."),
            (71, "(80) List of (label, exists) tuples to verify."),
            (82, "(84) Print header, project root, sensor list."),
            (87, "(91) Print each check; track overall ok flag."),
            (93, "(98) Return exit code 1 if anything missing, else 0."),
            (101, "cmd_load_test — integration test for todo #3 loaders."),
            (103, "numpy for RMS calculation demo."),
            (105, "(105) Import all three loader factories."),
            (110, "load_knowledge() — loads 12 JSON files into KnowledgeStore."),
            (111, "(114) Print GMF frequencies and AN9 bearing IDs as sanity checks."),
            (117, "(120) load_baselines() — reads baselines.json template."),
            (123, "(131) Loop Healthy and Damaged .mat files through load_mat_signal."),
            (126, "RMS of AN3 waveform — quick signal sanity metric."),
            (134, "Print next step hint: implement src/analysis/."),
            (138, "main() — dispatch subcommand to handler."),
            (141, "(145) scaffold-check and load-test implemented."),
            (147, "(153) build-baselines and analyze return code 2 (not implemented)."),
            (158, "(159) __main__ guard for direct script execution."),
        ],
        "src/core/constants.py": [
            (1, "Docstring: NREL dataset-aligned constants."),
            (3, "Path from pathlib."),
            (5, "(6) PROJECT_ROOT = two parents up from this file (repo root)."),
            (8, "(10) KNOWLEDGE_DIR, DATA_DIR, REPORTS_DIR paths."),
            (12, "(13) HEALTHY_DATA_DIR and DAMAGED_DATA_DIR under data/."),
            (15, "BASELINES_PATH points to knowledge/baselines.json."),
            (17, "(19) Eight sensors AN3-AN10; 40 kHz sample rate."),
            (21, "(23) NREL benchmark: 1800 rpm HSS, 22.09 rpm main shaft."),
            (25, "(26) Healthy files have non-RPM Speed channel — use nominal RPM."),
        ],
        "src/core/types.py": [
            (1, "Shared dataclasses/enums passed between pipeline stages."),
            (13, "(18) GearboxCondition enum: healthy, damaged, unknown."),
            (21, "(27) EvidenceStatus: normal, alert, alarm, not_available."),
            (30, "(44) SignalBundle — one recording's waveforms + metadata."),
            (46, "(51) __post_init__ normalizes sensor arrays to 1D float."),
            (53, "(58) duration_seconds property from first sensor length / sample rate."),
            (61, "(68) AnalysisResult — output of one tool on one sensor."),
            (71, "(82) Evidence — auditable fact for reasoning engine."),
            (85, "(95) Hypothesis — ranked failure hypothesis for report."),
        ],
        "src/core/__init__.py": [
            (1, "Re-exports constants and types for convenient `from src.core import ...`."),
            (3, "(12) Import all path/sensor constants."),
            (13, "(20) Import all shared dataclasses/enums."),
            (22, "(37) __all__ lists public API symbols."),
        ],
        "src/loaders/__init__.py": [
            (1, "Package docstring for loaders."),
            (3, "(5) Re-export BaselineStore, KnowledgeStore, load functions, detect_condition."),
            (7, "(14) __all__ public loader API."),
        ],
        "src/loaders/knowledge.py": [
            (1, "Load and query JSON knowledge base."),
            (13, "(26) KNOWLEDGE_FILES tuple — 12 JSON files loaded at startup."),
            (28, "(32) STAGE_GMF_KEYS maps stage_id to frequency_reference mesh key."),
            (35, "(47) KnowledgeStore — in-memory KB with query methods."),
            (49, "(55) _load_all reads each JSON; raises if missing."),
            (57, "(72) _resolve_bearing_inherits copies parent hz_at_* for inherits entries."),
            (74, "(76) loaded_file_count property."),
            (78, "(82) raw(filename) returns parsed JSON dict."),
            (84, "(92) failure_mode_aliases and normalize_failure_mode for id mapping."),
            (94, "(99) get_failure_mode looks up gear_failures.json entry."),
            (101, "(103) get_sensor_stage from gearbox_kinematics sensor_to_stage_mapping."),
            (105, "(111) get_sensors_for_stage from component_registry stages."),
            (113, "(117) _operating_point_key picks hz_at_1200 vs hz_at_1800 by RPM."),
            (119, "(126) get_gmf_hz — gear mesh frequency for a stage."),
            (128, "(143) get_gmf_for_sensor — all relevant GMF targets for a sensor."),
            (145, "(162) get_bearing_frequencies — BPFO/BPFI/BSF/FTF at operating point."),
            (164, "(171) get_bearings_for_sensor — bearing IDs monitored by sensor."),
            (173, "(177) get_tool_config — analysis tool parameters from catalog."),
            (179, "(180) get_data_loader_metadata — .mat file format rules."),
            (183, "(185) load_knowledge factory function."),
        ],
        "src/loaders/signal.py": [
            (1, "Load NREL benchmark .mat vibration recordings."),
            (19, "(36) detect_condition — path substring or H/D filename prefix."),
            (39, "(55) _resolve_hss_rpm — healthy uses nominal 1800; damaged uses mean(Speed)."),
            (58, "(101) load_mat_signal — main loader producing SignalBundle."),
            (75, "(77) Validate all 8 sensor variables present in .mat."),
            (84, "(86) All sensors must have equal sample counts."),
            (88, "(91) Optional Speed and Torque channels."),
            (93, "(101) Assemble and return SignalBundle."),
        ],
        "src/loaders/baseline_store.py": [
            (1, "Read/write healthy baseline statistics in baselines.json."),
            (12, "(22) BaselineStore — lazy-load JSON baseline file."),
            (24, "(28) load() caches parsed JSON."),
            (30, "(37) save() writes JSON with indent=2."),
            (39, "(41) status property from JSON status field."),
            (43, "(53) is_populated() — false while template has null RMS values."),
            (55, "(59) get_sensor — per-sensor baseline dict."),
            (61, "(71) get_metric — nested key lookup e.g. time_domain.rms."),
            (73, "(78) get_thresholds — alert 1.5x and alarm 2.0x multipliers."),
            (80, "(98) update_sensor with deep merge for baseline_builder."),
            (101, "(102) load_baselines factory."),
        ],
        "src/analysis/__init__.py": [(1, "STUB: Future RMS, FFT, envelope, physics tools.")],
        "src/planner/__init__.py": [(1, "STUB: Future screening and analysis planning.")],
        "src/reasoning/__init__.py": [(1, "STUB: Future evidence, failure knowledge, hypothesis scoring.")],
        "src/reporting/__init__.py": [(1, "STUB: Future analyst-style report generation.")],
        "knowledge/_validate_consistency.py": [
            (1, "(5) Loads all knowledge/*.json files into dict."),
            (7, "(18) Cross-checks sensor stage mapping across 3 JSON sources."),
            (20, "(23) Verifies overall gear ratio product = 81.49."),
            (25, "(33) GMF values match between kinematics and frequency_reference."),
            (35, "(44) All expected bearing IDs present in frequency_reference."),
            (46, "(52) Warns on missing hz_at_1200 for bearings."),
            (54, "(63) damage_locations vs gearbox_damage_history consistency."),
            (65, "(70) gear_failures damage_location references valid."),
            (72, "(84) Counts null baseline values (expected before healthy processing)."),
            (86, "(90) hypothesis_rules reference valid failure_mode ids."),
            (92, "(98) sensor_locations naming warnings."),
            (100, "(109) Prints errors, warnings, missing counts."),
        ],
    }

    sections.append(("3. PYTHON SOURCE — LINE-BY-LINE", ""))
    for rel, anns in py_annotations.items():
        content = annotate_py_file(rel, anns)
        sections.append((f"3.x {rel}", content))

    sections.append(("4. KNOWLEDGE BASE JSON FILES", """
4.1 component_registry.json (162 lines)
Central registry linking gearbox structure to sensors and damage locations.
- gearbox_name, overall_ratio 81.49, planetary_configuration (3 planets, floating sun)
- power_flow: rotor -> planetary -> LS shaft -> IMS -> HSS -> generator at 1800 rpm
- stages: per-stage sensors_primary and sensors_influenced
- sensor_registry: each AN3-AN10 maps to stage_primary, component, monitoring_groups, bearings
- damage_locations damage_1..damage_7: NREL Table 5 teardown locations with verified_failures
- naming_conventions and external_knowledge_files cross-references

4.2 frequency_reference.json (335 lines)
NREL Round Robin Tables 3.1/3.2 — all diagnostic frequencies.
- operating_points: op_1800 (22.09/1800 rpm) and op_1200 alternate
- shaft_frequencies: rotor through generator shaft Hz at both operating points
- gear_mesh_frequencies: planetary 36.45 Hz, IMS 172.5 Hz, HSS 660 Hz
- gear_tooth_fault_frequencies per gear element
- sideband_modulation: SER thresholds (healthy <=1.0, severe >=3.0) for HSS GMF
- bearing_defect_frequencies: 13 bearing IDs with BPFO/BPFI/BSF/FTF; some use inherits
- envelope_bands_hz: demodulation bands per sensor group (planetary 8-18 kHz, etc.)

4.3 gear_failures.json (233 lines)
12 failure modes with vibration indicators and recommended analyses.
Verified in dataset: scuffing, fretting_corrosion, polishing_wear, bearing_damage,
overheating, dents, assembly_damage.
Engineering inference only: surface_fatigue, gear_wear, misalignment, imbalance, looseness.
Each mode includes: description, causes, progression, vibration_indicators, primary_sensors,
recommended_analyses, recommended_actions, damage_locations where applicable.

4.4 gearbox_damage_history.json (118 lines)
NREL Table 5 damage assessment for the benchmark damaged gearbox.
- Root cause: assembly damage + oil starvation from loss-of-oil events
- nrel_table_5_damage: 7 damage entries linked to damage_location_ids
- observed_damage by stage with severity/confidence
- reasoning_guidance: which failure modes to consider per abnormal stage
- analyst_note: IMS gear damage weak in vibration; use trend + AN6 envelope

4.5 gearbox_kinematics.json (198 lines)
Detailed kinematics and analysis method availability.
- operating_conditions from NREL Table 4 (40 kHz, 10 min total dataset)
- gear_train tooth counts and stage ratios (5.71 x 3.57 x 4.0 = 81.49)
- derived_kinematics GMF values cross-referenced to frequency_reference
- failure_analysis_mapping: which tools to run per failure display name
- available_analysis_methods flags (order_tracking=false)

4.6 gearbox_structure.json (102 lines)
Simplified structural view with reasoning_rules per stage.
- minimum_sensor_agreement: planetary and HSS need 2+ sensors; IMS/LS need 1
- confidence_boost_if_multiple_sensors_agree for planetary and HSS stages

4.7 sensor_locations.json (439 lines)
Rich per-sensor metadata for AN3-AN10.
Each sensor: name, component, stage, mounting, model (IMI 626B02 or 622B01),
purpose[], related_failures[], confidence{} per field.
sensor_relationships groups sensors by stage and monitoring function.
stage_hierarchy power_flow and component lists.

4.8 bearing_catalog.json (115 lines)
Physical bearing inventory: type, manufacturer, part number, position.
Links bearings to sensors, damage_location_ids, and verified_failures where known.
Sections: planet_carrier, planet, low_speed_shaft, intermediate_speed_shaft, high_speed_shaft.

4.9 analysis_tool_catalog.json (150 lines)
Defines 12 analysis tools: rms, kurtosis, fft, peak_detection, band_energy,
gear_mesh_frequency, sideband_analysis, shaft_frequency, bearing_frequencies,
envelope_analysis, baseline_comparison, trend_analysis.
Each tool: domain, parameters, frequency/baseline sources.
screening_sequence: rms -> kurtosis -> baseline_comparison.
deep_dive_triggers map abnormal screening results to follow-on tools.

4.10 hypothesis_rules.json (143 lines)
Rule-based hypothesis engine configuration for Phase 1.
- evidence_weights for scoring (envelope_bearing_peak 0.7, ser_above_threshold 0.8)
- stage_sensor_agreement minimums
- 8 hypothesis_rules (HSS scuffing, IMS gear, HS downwind bearing, IMS bearing AN6,
  planetary ring/sun, planet carrier, misalignment, imbalance)
- disambiguation_matrix for scuffing vs polishing and gear vs bearing

4.11 baselines.json (71 lines)
TEMPLATE — status template_pending_healthy_mat_processing.
Per-sensor null placeholders for time_domain (rms, kurtosis, crest_factor),
spectral_bands (GMF energies), bearing_envelope peaks.
alert_thresholds: 1.5x alert, 2.0x alarm multipliers on healthy baseline.
To populate: process H1.mat-H10.mat through analysis tools, store median statistics.

4.12 data_loader_metadata.json (43 lines)
.mat file format specification discovered from H1.mat and D1.mat inspection.
- 40 kHz, 60 s, 2.4M samples per channel, m/s^2 units
- healthy: Speed channel NOT rpm — use nominal 1800 HSS rpm
- damaged: Speed = HSS rpm via mean(speed array); includes Torque channel
- condition_detection by_path_substring Healthy/Damaged
"""))

    sections.append(("5. CURSOR PLAN FILES (REFERENCE ONLY)", """
.cursor/plans/phase_1_vertical_slice_906688f0.plan.md — Implementation plan for Phase 1 vertical
slice with todo tracking (scaffold, loaders, analysis, reasoning, reporting).

.cursor/plans/knowledge_base_review_10d0f579.plan.md — Knowledge base review and consistency
validation plan that produced the current JSON structure.
These are IDE planning artifacts, not runtime code.
"""))

    sections.append(("6. DATA FLOW (IMPLEMENTED PATH)", """
1. User runs: py -m src load-test
2. pipeline.cmd_load_test() calls load_knowledge()
   -> KnowledgeStore loads 12 JSON files, resolves bearing inherits
3. load_baselines() -> BaselineStore reads baselines.json (template, not populated)
4. load_mat_signal(H1.mat) and load_mat_signal(D1.mat):
   a. scipy.io.loadmat reads AN3-AN10, Speed, Torque
   b. detect_condition() uses path or filename prefix
   c. _resolve_hss_rpm() applies healthy nominal vs damaged mean speed rules
   d. Returns SignalBundle with normalized 1D float arrays
5. Demo prints RMS, condition, HSS rpm, GMF targets for AN7
6. Future: analysis tools -> evidence -> hypothesis rules -> report

CLI commands:
  py -m src scaffold-check  — verify directories exist
  py -m src load-test       — test loaders (requires data/ .mat files)
  py -m src build-baselines — NOT IMPLEMENTED (exit 2)
  py -m src analyze FILE    — NOT IMPLEMENTED (exit 2)
"""))

    sections.append(("7. KEY DESIGN DECISIONS", """
- JSON knowledge base separate from Python — enables validation, versioning, future LLM context
- KnowledgeStore query API hides JSON structure from analysis/reasoning code
- SignalBundle as universal input type — all 8 sensors in one immutable dataclass
- Healthy vs damaged speed handling differs per NREL documentation (critical for frequency scaling)
- Bearing inherits pattern avoids duplicating identical defect frequencies (HS-SH-C inherits HS-SH-B)
- Baseline template with explicit nulls — is_populated() gates screening until H1-H10 processed
- Phase 1 uses hypothesis_rules.json weights — no LLM yet
- data/ and reports/ gitignored — large binaries and generated output stay local
"""))

    return sections


def main() -> Path:
    OUTPUT_PDF.parent.mkdir(parents=True, exist_ok=True)

    pdf = GuidePDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    pdf.section_title("Gearbox Analyst POC", 1)
    pdf.body(f"Complete Codebase Guide\nGenerated: {date.today().isoformat()}\n"
             f"Repository: {PROJECT_ROOT}")

    for title, body in build_sections():
        pdf.add_page()
        pdf.section_title(title, 1)
        if body.strip().startswith("L001:") or body.strip().startswith("FILE:"):
            pdf.code_block(body)
        else:
            pdf.body(body)

    # Append full annotated source for main Python files
    pdf.add_page()
    pdf.section_title("APPENDIX A — FULL PYTHON SOURCE LISTINGS", 1)
    for py_path in sorted(PROJECT_ROOT.glob("src/**/*.py")):
        rel = py_path.relative_to(PROJECT_ROOT).as_posix()
        if "__pycache__" in rel:
            continue
        pdf.section_title(rel, 2)
        pdf.code_block(py_path.read_text(encoding="utf-8"))

    pdf.add_page()
    pdf.section_title("APPENDIX B — VALIDATION SCRIPT SOURCE", 1)
    val = PROJECT_ROOT / "knowledge" / "_validate_consistency.py"
    pdf.code_block(val.read_text(encoding="utf-8"))

    pdf.output(str(OUTPUT_PDF))
    return OUTPUT_PDF


if __name__ == "__main__":
    out = main()
    print(f"PDF written to: {out}")

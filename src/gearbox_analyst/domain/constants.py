"""Project-wide constants aligned with NREL benchmarking dataset."""

from pathlib import Path

# Repository root (gear_box_analyst_poc/)
PROJECT_ROOT = Path(__file__).resolve().parents[3]

KNOWLEDGE_DIR = PROJECT_ROOT / "knowledge"
KNOWLEDGE_ACTIVE_DIR = KNOWLEDGE_DIR / "active"
KNOWLEDGE_MANIFEST_PATH = KNOWLEDGE_DIR / "manifest.json"
KNOWLEDGE_PROPOSALS_DIR = KNOWLEDGE_DIR / "proposals"
KNOWLEDGE_VERSIONS_DIR = KNOWLEDGE_DIR / "versions"
RESEARCH_DIR = PROJECT_ROOT / "docs" / "research"
RESEARCH_INBOX_DIR = RESEARCH_DIR / "inbox"
RESEARCH_STAGED_DIR = RESEARCH_DIR / "staged"
RESEARCH_INTEGRATED_DIR = RESEARCH_DIR / "integrated"
DATA_DIR = PROJECT_ROOT / "data"
REPORTS_DIR = PROJECT_ROOT / "reports"
PLANNER_GATE_PATH = REPORTS_DIR / "planner_gate.json"

HEALTHY_DATA_DIR = DATA_DIR / "Healthy"
DAMAGED_DATA_DIR = DATA_DIR / "Damaged"

BASELINES_PATH = KNOWLEDGE_ACTIVE_DIR / "baselines.json"

# NREL dataset: 40 kHz, 8 accelerometer channels AN3–AN10
SENSOR_IDS = ("AN3", "AN4", "AN5", "AN6", "AN7", "AN8", "AN9", "AN10")
SAMPLE_RATE_HZ = 40_000

# Benchmark dynamometer test condition (Table 4)
NOMINAL_HSS_RPM = 1800.0
NOMINAL_MAIN_SHAFT_RPM = 22.09

# Healthy .mat files use a non-RPM Speed channel; use nominal speed for analysis.
HEALTHY_SPEED_IS_NOMINAL_RPM = True

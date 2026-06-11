"""Domain models and investigation case state."""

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

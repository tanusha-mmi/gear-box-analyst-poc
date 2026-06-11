"""Tool definitions for planner and LLM function-calling."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class ToolParameter:
    name: str
    type: str
    description: str
    required: bool = True


@dataclass(frozen=True)
class ToolDefinition:
    name: str
    description: str
    parameters: list[ToolParameter] = field(default_factory=list)


TOOL_DEFINITIONS: list[ToolDefinition] = [
    ToolDefinition(
        name="load_recording",
        description="Load a NREL .mat vibration recording into working memory.",
        parameters=[
            ToolParameter("mat_file", "string", "Path to .mat file", required=False),
        ],
    ),
    ToolDefinition(
        name="screen_recording",
        description="Compare RMS on all sensors AN3-AN10 against healthy baselines.",
        parameters=[],
    ),
    ToolDefinition(
        name="run_analysis",
        description="Run one analysis tool on one sensor waveform.",
        parameters=[
            ToolParameter("sensor_id", "string", "Sensor AN3-AN10"),
            ToolParameter(
                "tool_id",
                "string",
                "Analysis tool: rms, fft, envelope_analysis, sideband_analysis, "
                "gear_mesh_frequency, bearing_frequencies, band_energy, kurtosis",
            ),
        ],
    ),
    ToolDefinition(
        name="query_knowledge",
        description="Query engineering knowledge base (frequencies, failures, damage history).",
        parameters=[
            ToolParameter(
                "query",
                "string",
                "Query type: gmf_for_sensor, bearings_for_sensor, failure_mode, "
                "damage_guidance, tool_catalog, sensor_stage",
            ),
            ToolParameter("sensor_id", "string", "Sensor id when applicable", required=False),
            ToolParameter("failure_mode_id", "string", "Failure mode id when applicable", required=False),
            ToolParameter("stage_id", "string", "Stage id for damage_guidance", required=False),
        ],
    ),
    ToolDefinition(
        name="collect_evidence",
        description="Merge screening and analysis outputs into numbered evidence items.",
        parameters=[],
    ),
    ToolDefinition(
        name="evaluate_hypotheses",
        description="Score failure hypotheses using hypothesis_rules.json.",
        parameters=[],
    ),
    ToolDefinition(
        name="list_available_analyses",
        description="List analysis tools appropriate for a sensor based on screening status.",
        parameters=[
            ToolParameter("sensor_id", "string", "Sensor AN3-AN10"),
        ],
    ),
    ToolDefinition(
        name="compare_trend",
        description=(
            "Compare RMS (or other metric) across sibling recordings in the same folder "
            "(e.g. D1–D10) to detect emerging IMS or stage drift when single-file screening is ambiguous."
        ),
        parameters=[
            ToolParameter(
                "sensor_ids",
                "array",
                "Sensors to track (default: alarm/alert sensors + AN6)",
                required=False,
            ),
            ToolParameter(
                "mat_files",
                "array",
                "Explicit .mat paths; auto-discovers siblings when omitted",
                required=False,
            ),
            ToolParameter(
                "metric",
                "string",
                "Metric to compare (default: rms)",
                required=False,
            ),
        ],
    ),
]

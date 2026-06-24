"""MCP server for gearbox analyst — exposes investigation, case lookup, and knowledge queries."""

import json
import sys
from pathlib import Path
from datetime import datetime
from typing import Optional

from mcp.server.fastmcp import FastMCP

# Add project root to path so src imports work
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.gearbox_analyst.capabilities.reports import run_pipeline
from src.gearbox_analyst.infrastructure.loaders import KnowledgeStore, load_baselines
from src.gearbox_analyst.infrastructure.persistence.case_store import CaseStore
from src.gearbox_analyst.domain.constants import PROJECT_ROOT


# Initialize server
server = FastMCP("gearbox-analyst")

# Global state: case index and knowledge
_case_index = {}  # {recording_name: [uuid, ...]} sorted by creation time descending
_knowledge = None
_baselines = None


def _build_case_index():
    """Scan case_store and build recording -> uuid mapping."""
    global _case_index
    _case_index = {}
    case_store_dir = PROJECT_ROOT / "case_store"
    if not case_store_dir.exists():
        return

    # Read all case files
    cases_by_recording = {}
    for case_file in case_store_dir.glob("*.json"):
        try:
            with open(case_file) as f:
                case_data = json.load(f)
            case_id = case_data.get("case_id")
            recording_paths = case_data.get("recording_paths", [])
            created_at = case_data.get("created_at", "")

            if recording_paths and case_id:
                recording_path = Path(recording_paths[0])
                recording_name = recording_path.stem  # e.g., "D7" from "D7.mat"

                if recording_name not in cases_by_recording:
                    cases_by_recording[recording_name] = []

                cases_by_recording[recording_name].append({
                    "uuid": case_id,
                    "created_at": created_at,
                    "path": case_file
                })
        except Exception:
            pass

    # Sort by creation time (newest first)
    for recording_name in cases_by_recording:
        cases_by_recording[recording_name].sort(
            key=lambda x: x["created_at"],
            reverse=True
        )

    _case_index = cases_by_recording


def _load_knowledge():
    """Load knowledge store and baselines."""
    global _knowledge, _baselines
    try:
        _knowledge = KnowledgeStore()
        _baselines = load_baselines()
    except Exception as e:
        raise RuntimeError(f"Failed to load knowledge/baselines. Run 'python -m src build-baselines' first. Error: {e}")


@server.tool()
def investigate(recording_id: str) -> dict:
    """Run investigation on a recording using the deterministic pipeline.

    Args:
        recording_id: Recording ID (e.g., "D7", "H3")

    Returns:
        Screening and hypothesis summary
    """
    if _knowledge is None:
        _load_knowledge()

    # Resolve recording path
    possible_dirs = [
        PROJECT_ROOT / "data" / "Damaged" / f"{recording_id}.mat",
        PROJECT_ROOT / "data" / "Healthy" / f"{recording_id}.mat",
    ]

    recording_path = None
    for path in possible_dirs:
        if path.exists():
            recording_path = path
            break

    if not recording_path:
        raise ValueError(f"Recording {recording_id}.mat not found in data/Damaged/ or data/Healthy/")

    # Run pipeline
    try:
        result = run_pipeline(recording_path, knowledge=_knowledge, baselines=_baselines)
    except Exception as e:
        raise RuntimeError(f"Investigation failed: {e}")

    # Extract top 3 hypotheses
    hypotheses_out = []
    for hyp in (result.hypotheses or [])[:3]:
        hypotheses_out.append({
            "failure_mode": hyp.failure_mode_name,
            "component": hyp.component,
            "score": hyp.score,
            "confidence": hyp.confidence
        })

    # Extract screening summary
    alarm_sensors = []
    alert_sensors = []
    if result.screening:
        for sensor_id, screening in result.screening.sensors.items():
            if screening.status == "alarm":
                alarm_sensors.append(sensor_id)
            elif screening.status == "alert":
                alert_sensors.append(sensor_id)

    return {
        "recording": recording_id,
        "condition": "damaged" if result.screening and (alarm_sensors or alert_sensors) else "healthy",
        "alarm_sensors": alarm_sensors,
        "alert_sensors": alert_sensors,
        "top_hypothesis": hypotheses_out[0] if hypotheses_out else None,
        "hypotheses": hypotheses_out,
        "evidence_count": len(result.evidence.items) if result.evidence else 0,
        "recommendation": hypotheses_out[0]["failure_mode"] if hypotheses_out else "No diagnosis"
    }


@server.tool()
def get_case(recording_id: str) -> dict:
    """Load a case from case_store by recording ID.

    Args:
        recording_id: Recording ID (e.g., "D7")

    Returns:
        Full case dict from JSON
    """
    if recording_id not in _case_index:
        raise ValueError(f"No cases found for recording {recording_id}")

    # Get most recent UUID
    uuid = _case_index[recording_id][0]["uuid"]
    case_file = _case_index[recording_id][0]["path"]

    try:
        with open(case_file) as f:
            case_data = json.load(f)
        case_data["recording_id"] = recording_id
        return case_data
    except Exception as e:
        raise RuntimeError(f"Failed to load case {uuid}: {e}")


@server.tool()
def list_cases(recording_filter: Optional[str] = None) -> list:
    """List all cases in case_store.

    Args:
        recording_filter: Optional pattern to filter (e.g., "D" for all damaged)

    Returns:
        List of case summaries
    """
    results = []

    for recording_name in sorted(_case_index.keys()):
        if recording_filter and recording_filter.upper() not in recording_name.upper():
            continue

        uuid = _case_index[recording_name][0]["uuid"]
        case_file = _case_index[recording_name][0]["path"]

        try:
            with open(case_file) as f:
                case_data = json.load(f)

            hyp = (case_data.get("hypotheses") or [{}])[0]
            results.append({
                "recording": recording_name,
                "case_id": uuid,
                "hypothesis": hyp.get("failure_mode_name", "Unknown"),
                "score": hyp.get("score", 0),
                "status": case_data.get("status", "unknown"),
                "timestamp": case_data.get("created_at", "")
            })
        except Exception:
            pass

    return results


@server.tool()
def get_bearing_frequencies(sensor_id: str, hss_rpm: int = 1800) -> dict:
    """Get bearing fault frequencies for a sensor.

    Args:
        sensor_id: Sensor ID (e.g., "AN9")
        hss_rpm: High-speed shaft RPM (default 1800)

    Returns:
        {BPFO, BPFI, BSF, FTF} in Hz
    """
    if _knowledge is None:
        _load_knowledge()

    try:
        # Get bearing for this sensor
        bearings = _knowledge.get_bearings_for_sensor(sensor_id)
        if not bearings:
            raise ValueError(f"No bearing found for sensor {sensor_id}")

        bearing_id = bearings[0]
        freqs = _knowledge.get_bearing_frequencies(bearing_id, hss_rpm)

        return {
            "sensor": sensor_id,
            "bearing_id": bearing_id,
            "hss_rpm": hss_rpm,
            "BPFO_hz": freqs.get("BPFO"),
            "BPFI_hz": freqs.get("BPFI"),
            "BSF_hz": freqs.get("BSF"),
            "FTF_hz": freqs.get("FTF")
        }
    except Exception as e:
        raise RuntimeError(f"Failed to get bearing frequencies: {e}")


@server.tool()
def get_gmf(stage: str, hss_rpm: int = 1800) -> dict:
    """Get gear mesh frequency for a stage.

    Args:
        stage: Stage ID (e.g., "planetary", "ims", "hss")
        hss_rpm: High-speed shaft RPM (default 1800)

    Returns:
        GMF in Hz and formula
    """
    if _knowledge is None:
        _load_knowledge()

    try:
        gmf_hz = _knowledge.get_gmf_hz(stage, hss_rpm)

        return {
            "stage": stage,
            "hss_rpm": hss_rpm,
            "gmf_hz": gmf_hz,
            "formula": "GMF = teeth_count × (rpm / 60)"
        }
    except Exception as e:
        raise RuntimeError(f"Failed to get GMF: {e}")


@server.tool()
def get_failure_mode(failure_mode_id: str) -> dict:
    """Get failure mode definition and physics.

    Args:
        failure_mode_id: Failure mode ID (e.g., "scuffing", "pitting", "bearing_damage")

    Returns:
        Failure mode definition with mechanism and signature
    """
    if _knowledge is None:
        _load_knowledge()

    try:
        mode = _knowledge.get_failure_mode(failure_mode_id)
        if not mode:
            raise ValueError(f"Unknown failure mode: {failure_mode_id}")

        return {
            "id": failure_mode_id,
            "name": mode.get("name"),
            "mechanism": mode.get("mechanism"),
            "signature": mode.get("signature"),
            "progression": mode.get("progression")
        }
    except Exception as e:
        raise RuntimeError(f"Failed to get failure mode: {e}")


@server.tool()
def get_sensor_screening(recording_id: str) -> dict:
    """Get sensor RMS and alarm status for a recording.

    Args:
        recording_id: Recording ID (e.g., "D7")

    Returns:
        Per-sensor RMS, baseline ratio, and status
    """
    case_data = get_case(recording_id)
    screening = case_data.get("screening_summary", {})
    sensors = screening.get("sensors", {})

    result = {
        "recording": recording_id,
        "alarm_sensors": screening.get("alarm_sensors", []),
        "alert_sensors": screening.get("alert_sensors", []),
        "sensors": {}
    }

    for sensor_id, data in sensors.items():
        result["sensors"][sensor_id] = {
            "rms": data.get("rms"),
            "baseline_rms": data.get("baseline_rms"),
            "ratio": data.get("ratio"),
            "status": data.get("status")
        }

    return result


def main():
    """Start the MCP server."""
    # Initialize case index and knowledge
    _build_case_index()
    _load_knowledge()

    # Start server on stdio
    server.run()


if __name__ == "__main__":
    main()

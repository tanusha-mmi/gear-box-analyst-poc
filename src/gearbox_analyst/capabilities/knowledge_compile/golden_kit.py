"""Frozen golden knowledge kits — verify inputs and restore exact version snapshots."""

from __future__ import annotations

import hashlib
import json
import shutil
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

# Local path constants avoid importing domain.constants (circular import via knowledge loader).
PROJECT_ROOT = Path(__file__).resolve().parents[4]
KNOWLEDGE_DIR = PROJECT_ROOT / "knowledge"
DATA_DIR = PROJECT_ROOT / "data"
HEALTHY_DATA_DIR = DATA_DIR / "Healthy"
DAMAGED_DATA_DIR = DATA_DIR / "Damaged"
RESEARCH_DIR = PROJECT_ROOT / "docs" / "research"
RESEARCH_INBOX_DIR = RESEARCH_DIR / "inbox"
RESEARCH_INTEGRATED_DIR = RESEARCH_DIR / "integrated"
RESEARCH_STAGED_DIR = RESEARCH_DIR / "staged"

KNOWLEDGE_FILES = (
    "component_registry.json",
    "frequency_reference.json",
    "gear_failures.json",
    "gearbox_damage_history.json",
    "gearbox_kinematics.json",
    "gearbox_structure.json",
    "sensor_locations.json",
    "bearing_catalog.json",
    "analysis_tool_catalog.json",
    "hypothesis_rules.json",
    "sources_bibliography.json",
    "baselines.json",
    "data_loader_metadata.json",
    "knowledge_graph.json",
    "reasoning.json",
)

GOLDEN_KNOWLEDGE_DIR = PROJECT_ROOT / "golden_knowledge"
BASE_DOCUMENTS_DIR = RESEARCH_DIR / "base-documents"
SENSOR_ASSETS_DIR = PROJECT_ROOT / "docs" / "assets" / "nrel_grc_sensors"

PDF_SEARCH_DIRS = (
    BASE_DOCUMENTS_DIR,
    RESEARCH_INBOX_DIR,
    RESEARCH_INTEGRATED_DIR,
    RESEARCH_STAGED_DIR,
)

EXTRA_REFERENCE_PDFS: tuple[dict[str, Any], ...] = (
    {
        "canonical_name": "53062.pdf",
        "content_hash": "597b4458b8fc8026",
        "citation_id": "nrel_failure_analysis_sr5000",
        "aliases": (
            "NREL-SR-5000-53062.pdf",
            "SR-5000-53062.pdf",
            "Gearbox Reliability Collaborative Failure Analysis Report.pdf",
        ),
    },
    {
        "canonical_name": "1048981.pdf",
        "content_hash": "5cb0e25fe3edff66",
        "citation_id": "nrel_round_robin",
        "aliases": (
            "NREL GRC Vibration Analysis Round Robin.pdf",
            "Wind Turbine Gearbox Condition Monitoring Round Robin.pdf",
        ),
    },
)

SENSOR_ASSETS_REQUIRED = (
    "figure_05_sensor_diagram_crop.png",
    "sensor_locations_tag_diagram.png",
    "sensor_grey_index.png",
    "sensor_annotation_layout.json",
)

HEALTHY_MAT_FILES = tuple(f"H{n}.mat" for n in range(1, 11))
DAMAGED_MAT_FILES = tuple(f"D{n}.mat" for n in range(1, 11))


@dataclass
class GoldenVerifyResult:
    ok: bool
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    messages: list[str] = field(default_factory=list)


@dataclass
class GoldenRestoreResult:
    success: bool
    messages: list[str] = field(default_factory=list)


def _load_manifest_json() -> dict[str, Any]:
    path = KNOWLEDGE_DIR / "manifest.json"
    if not path.is_file():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def _content_hash(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def golden_kit_dir(version: str = "v5") -> Path:
    return GOLDEN_KNOWLEDGE_DIR / version


def golden_knowledge_dir(version: str = "v5") -> Path:
    return golden_kit_dir(version) / "knowledge"


def sources_spec_path(version: str = "v5") -> Path:
    return golden_kit_dir(version) / "sources.json"


def checksums_path(version: str = "v5") -> Path:
    return golden_kit_dir(version) / "checksums.json"


def golden_manifest_path(version: str = "v5") -> Path:
    return golden_kit_dir(version) / "manifest.json"


def _json_file_hash(path: Path) -> str:
    return _content_hash(path)


def _iter_pdf_files() -> list[Path]:
    paths: list[Path] = []
    seen: set[Path] = set()
    for directory in PDF_SEARCH_DIRS:
        if not directory.is_dir():
            continue
        for path in sorted(directory.rglob("*.pdf")):
            resolved = path.resolve()
            if resolved in seen:
                continue
            seen.add(resolved)
            paths.append(path)
    return paths


def _find_pdf_by_hash(content_hash: str) -> Path | None:
    for path in _iter_pdf_files():
        if _content_hash(path) == content_hash:
            return path
    return None


def _build_research_pdf_spec(compiled_sources: dict[str, str]) -> list[dict[str, Any]]:
    by_hash: dict[str, dict[str, Any]] = {}
    for name, content_hash in compiled_sources.items():
        entry = by_hash.get(content_hash)
        if entry is None:
            entry = {
                "content_hash": content_hash,
                "canonical_name": name,
                "aliases": [],
                "from_v5_compile": True,
            }
            by_hash[content_hash] = entry
        elif name != entry["canonical_name"]:
            entry["aliases"].append(name)

    for extra in EXTRA_REFERENCE_PDFS:
        content_hash = extra["content_hash"]
        if content_hash not in by_hash:
            by_hash[content_hash] = {
                "content_hash": content_hash,
                "canonical_name": extra["canonical_name"],
                "aliases": list(extra.get("aliases", ())),
                "citation_id": extra.get("citation_id"),
                "from_v5_compile": False,
            }

    return sorted(by_hash.values(), key=lambda item: item["canonical_name"])


def _backup_restore_targets(version: str) -> Path:
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H-%M-%S")
    backup_dir = PROJECT_ROOT / "knowledge_backups" / f"pre-golden-restore-{timestamp}"
    backup_dir.mkdir(parents=True, exist_ok=True)

    active = KNOWLEDGE_DIR / "active"
    if active.is_dir():
        shutil.copytree(active, backup_dir / "active")
    manifest_path = KNOWLEDGE_DIR / "manifest.json"
    if manifest_path.is_file():
        shutil.copy2(manifest_path, backup_dir / "manifest.json")
    version_dir = KNOWLEDGE_DIR / "versions" / version
    if version_dir.is_dir():
        shutil.copytree(version_dir, backup_dir / "versions" / version)
    return backup_dir


def export_golden_kit(*, version: str = "v5") -> GoldenRestoreResult:
    """Freeze knowledge/versions/{version} + manifest into golden_knowledge/{version}/."""
    messages: list[str] = []
    src_version = KNOWLEDGE_DIR / "versions" / version
    manifest_path = KNOWLEDGE_DIR / "manifest.json"
    if not src_version.is_dir():
        return GoldenRestoreResult(False, [f"Knowledge version not found: {src_version}"])

    if not manifest_path.is_file():
        return GoldenRestoreResult(False, [f"Missing {manifest_path}"])

    kit_dir = golden_kit_dir(version)
    knowledge_dir = golden_knowledge_dir(version)
    if kit_dir.exists():
        shutil.rmtree(kit_dir)
    knowledge_dir.mkdir(parents=True)

    for filename in KNOWLEDGE_FILES:
        src = src_version / filename
        if not src.is_file():
            return GoldenRestoreResult(False, [f"Missing {src}"])
        shutil.copy2(src, knowledge_dir / filename)
        messages.append(f"Frozen {filename}")

    manifest_data = _load_manifest_json()
    active_version = manifest_data.get("active_version", "")
    if active_version != version:
        messages.append(
            f"Note: active version is {active_version or '(unknown)'}; frozen snapshot is {version}"
        )
    shutil.copy2(manifest_path, golden_manifest_path(version))

    checksums = {
        filename: _json_file_hash(knowledge_dir / filename) for filename in KNOWLEDGE_FILES
    }
    checksums_path(version).write_text(json.dumps(checksums, indent=2) + "\n", encoding="utf-8")

    sources = {
        "knowledge_version": version,
        "exported_at": datetime.now(timezone.utc).isoformat(),
        "research_pdfs": _build_research_pdf_spec(dict(manifest_data.get("compiled_sources", {}))),
        "vibration_data": {
            "healthy_dir": str(HEALTHY_DATA_DIR.relative_to(PROJECT_ROOT)),
            "damaged_dir": str(DAMAGED_DATA_DIR.relative_to(PROJECT_ROOT)),
            "healthy_files": list(HEALTHY_MAT_FILES),
            "damaged_files": list(DAMAGED_MAT_FILES),
        },
        "sensor_assets": {
            "dir": str(SENSOR_ASSETS_DIR.relative_to(PROJECT_ROOT)),
            "required_files": list(SENSOR_ASSETS_REQUIRED),
        },
    }
    sources_spec_path(version).write_text(json.dumps(sources, indent=2) + "\n", encoding="utf-8")

    messages.append(f"Golden kit written: {kit_dir}")
    return GoldenRestoreResult(True, messages)


def verify_golden_prerequisites(*, version: str = "v5") -> GoldenVerifyResult:
    """Check PDFs, vibration data, sensor assets, and golden checksums."""
    errors: list[str] = []
    warnings: list[str] = []
    messages: list[str] = []

    knowledge_dir = golden_knowledge_dir(version)
    if not knowledge_dir.is_dir():
        errors.append(f"Golden kit missing: {knowledge_dir} (run `knowledge golden export`)")
        return GoldenVerifyResult(False, errors, warnings, messages)

    spec_path = sources_spec_path(version)
    if not spec_path.is_file():
        errors.append(f"Missing {spec_path}")
        return GoldenVerifyResult(False, errors, warnings, messages)

    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    checksums_file = checksums_path(version)
    if checksums_file.is_file():
        expected_checksums = json.loads(checksums_file.read_text(encoding="utf-8"))
        for filename, expected in expected_checksums.items():
            path = knowledge_dir / filename
            if not path.is_file():
                errors.append(f"Golden knowledge missing {filename}")
                continue
            actual = _json_file_hash(path)
            if actual != expected:
                errors.append(f"Golden {filename} checksum mismatch (expected {expected}, got {actual})")
        if not any("checksum mismatch" in err or "Golden knowledge missing" in err for err in errors):
            messages.append(f"Golden knowledge checksums OK ({len(expected_checksums)} files)")
    else:
        warnings.append("No checksums.json — skipping knowledge file integrity check")

    pdf_ok = 0
    for entry in spec.get("research_pdfs", []):
        content_hash = entry["content_hash"]
        canonical = entry.get("canonical_name", content_hash)
        found = _find_pdf_by_hash(content_hash)
        if found is None:
            errors.append(f"PDF not found (hash {content_hash}, canonical {canonical})")
        else:
            pdf_ok += 1
    messages.append(f"Research PDFs: {pdf_ok}/{len(spec.get('research_pdfs', []))} found by hash")

    vib = spec.get("vibration_data", {})
    for label, directory_key, files in (
        ("healthy", "healthy_dir", vib.get("healthy_files", HEALTHY_MAT_FILES)),
        ("damaged", "damaged_dir", vib.get("damaged_files", DAMAGED_MAT_FILES)),
    ):
        directory = PROJECT_ROOT / vib.get(directory_key, "")
        missing = [name for name in files if not (directory / name).is_file()]
        if missing:
            errors.append(f"Missing {label} .mat files in {directory}: {', '.join(missing)}")
        else:
            messages.append(f"{label.title()} recordings OK ({len(files)} files)")

    sensor = spec.get("sensor_assets", {})
    sensor_dir = PROJECT_ROOT / sensor.get("dir", SENSOR_ASSETS_DIR.relative_to(PROJECT_ROOT))
    missing_assets = [
        name for name in sensor.get("required_files", SENSOR_ASSETS_REQUIRED) if not (sensor_dir / name).is_file()
    ]
    if missing_assets:
        warnings.append(
            f"Sensor map assets missing in {sensor_dir}: {', '.join(missing_assets)} "
            "(investigate still works; reports skip sensor overlay)"
        )
    else:
        messages.append("Sensor map assets OK")

    if not DATA_DIR.is_dir():
        errors.append(f"Missing data directory: {DATA_DIR}")

    return GoldenVerifyResult(len(errors) == 0, errors, warnings, messages)


def restore_golden_kit(
    *,
    version: str = "v5",
    skip_eval: bool = False,
    backup_existing: bool = True,
) -> GoldenRestoreResult:
    """Rebuild knowledge/ from golden_knowledge/{version}/ after verifying inputs."""
    verify = verify_golden_prerequisites(version=version)
    if not verify.ok:
        return GoldenRestoreResult(
            False,
            ["Prerequisite check failed:"] + verify.errors,
        )

    messages = list(verify.messages)
    for warning in verify.warnings:
        messages.append(f"Warning: {warning}")

    golden_manifest = golden_manifest_path(version)
    if not golden_manifest.is_file():
        return GoldenRestoreResult(False, [f"Missing {golden_manifest}"])

    knowledge_dir = golden_knowledge_dir(version)

    if backup_existing and KNOWLEDGE_DIR.is_dir():
        backup_dir = _backup_restore_targets(version)
        messages.append(f"Backed up active/manifest/versions/{version} to {backup_dir}")

    active_dir = KNOWLEDGE_DIR / "active"
    active_dir.mkdir(parents=True, exist_ok=True)
    version_dir = KNOWLEDGE_DIR / "versions" / version
    version_dir.mkdir(parents=True, exist_ok=True)

    for filename in KNOWLEDGE_FILES:
        src = knowledge_dir / filename
        shutil.copy2(src, active_dir / filename)
        shutil.copy2(src, version_dir / filename)

    shutil.copy2(golden_manifest, KNOWLEDGE_DIR / "manifest.json")
    messages.append(f"Restored knowledge/active/ and knowledge/versions/{version}/ from golden kit")

    if skip_eval:
        return GoldenRestoreResult(True, messages)

    from src.gearbox_analyst.capabilities.knowledge_compile.manifest import KnowledgeManifest
    from src.gearbox_analyst.capabilities.knowledge_compile.publish import _run_eval_gate

    manifest = KnowledgeManifest.load()
    if manifest.active_version != version:
        manifest.active_version = version
        manifest.save()
        messages.append(f"Set active_version to {version}")

    eval_ok, rate, eval_msg = _run_eval_gate(manifest)
    if not eval_ok:
        return GoldenRestoreResult(False, messages + [f"Eval gate failed after restore: {eval_msg}"])
    manifest.last_eval_pass_rate = rate
    manifest.save()
    messages.append(f"Eval gate passed ({eval_msg})")

    return GoldenRestoreResult(True, messages)

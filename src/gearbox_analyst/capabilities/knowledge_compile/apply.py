"""Apply proposal patches to knowledge JSON (conservative merge)."""

from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Any

from src.gearbox_analyst.capabilities.knowledge_compile.manifest import (
    ACTIVE_DIR,
    PATCHABLE_FILES,
)
from src.gearbox_analyst.capabilities.knowledge_compile.proposal import KnowledgeProposal


def _get_path(obj: dict[str, Any], path: str) -> Any:
    cur: Any = obj
    for part in path.split("."):
        if not isinstance(cur, dict):
            raise KeyError(f"Invalid path: {path}")
        cur = cur[part]
    return cur


def _set_path(obj: dict[str, Any], path: str, value: Any) -> None:
    parts = path.split(".")
    cur = obj
    for part in parts[:-1]:
        cur = cur.setdefault(part, {})
    cur[parts[-1]] = value


def _merge_dict(target: dict[str, Any], updates: dict[str, Any]) -> None:
    for key, val in updates.items():
        if isinstance(val, dict) and isinstance(target.get(key), dict):
            _merge_dict(target[key], val)
        else:
            target[key] = copy.deepcopy(val)


def _append_list_unique(target: list[Any], items: list[Any], *, key: str = "id") -> None:
    existing_ids = {
        item.get(key) for item in target if isinstance(item, dict) and key in item
    }
    for item in items:
        if isinstance(item, dict) and item.get(key) in existing_ids:
            continue
        target.append(copy.deepcopy(item))
        if isinstance(item, dict) and key in item:
            existing_ids.add(item[key])


def apply_operation(doc: dict[str, Any], operation: dict[str, Any]) -> None:
    op = operation["op"]
    path = operation["path"]
    value = operation["value"]

    if op == "set":
        _set_path(doc, path, copy.deepcopy(value))
    elif op == "merge_dict":
        target = _get_path(doc, path)
        if not isinstance(target, dict):
            raise ValueError(f"merge_dict requires dict at {path}")
        _merge_dict(target, value)
    elif op == "append_list":
        target = _get_path(doc, path)
        if not isinstance(target, list):
            raise ValueError(f"append_list requires list at {path}")
        if isinstance(value, list):
            _append_list_unique(target, value)
        else:
            _append_list_unique(target, [value])
    else:
        raise ValueError(f"Unknown operation: {op}")


def load_active_json(filename: str) -> dict[str, Any]:
    path = ACTIVE_DIR / filename
    return json.loads(path.read_text(encoding="utf-8"))


def apply_proposal_to_dicts(
    proposal: KnowledgeProposal,
    base: dict[str, dict[str, Any]],
) -> dict[str, dict[str, Any]]:
    """Return new dict of filename -> document with patches applied."""
    result = {k: copy.deepcopy(v) for k, v in base.items()}

    for patch in proposal.patches:
        if patch.file not in PATCHABLE_FILES:
            raise ValueError(f"Patch targets non-patchable file: {patch.file}")
        if patch.file not in result:
            result[patch.file] = load_active_json(patch.file)
        doc = result[patch.file]
        for operation in patch.operations:
            apply_operation(doc, operation)

    return result


def write_patched_active(docs: dict[str, dict[str, Any]]) -> None:
    ACTIVE_DIR.mkdir(parents=True, exist_ok=True)
    for filename, doc in docs.items():
        path = ACTIVE_DIR / filename
        path.write_text(json.dumps(doc, indent=2) + "\n", encoding="utf-8")

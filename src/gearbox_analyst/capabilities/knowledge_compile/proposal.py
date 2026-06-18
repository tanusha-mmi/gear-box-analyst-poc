"""Proposal datamodel — structured patches from research compile."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


@dataclass
class ProposalPatch:
    """One JSON file patch with dotted-path updates."""

    file: str
    operations: list[dict[str, Any]] = field(default_factory=list)
    rationale: str = ""


@dataclass
class KnowledgeProposal:
    proposal_id: str
    created_at: str
    source_documents: list[dict[str, str]]
    patches: list[ProposalPatch] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "proposal_id": self.proposal_id,
            "created_at": self.created_at,
            "source_documents": self.source_documents,
            "patches": [asdict(p) for p in self.patches],
            "errors": self.errors,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> KnowledgeProposal:
        patches = [
            ProposalPatch(
                file=p["file"],
                operations=list(p.get("operations", [])),
                rationale=p.get("rationale", ""),
            )
            for p in data.get("patches", [])
        ]
        return cls(
            proposal_id=data["proposal_id"],
            created_at=data["created_at"],
            source_documents=list(data.get("source_documents", [])),
            patches=patches,
            errors=list(data.get("errors", [])),
        )

    def save(self, proposal_dir: Path) -> Path:
        proposal_dir.mkdir(parents=True, exist_ok=True)
        path = proposal_dir / "proposal.json"
        path.write_text(json.dumps(self.to_dict(), indent=2) + "\n", encoding="utf-8")
        return path

    @classmethod
    def load(cls, proposal_dir: Path) -> KnowledgeProposal:
        path = proposal_dir / "proposal.json"
        if not path.is_file():
            raise FileNotFoundError(f"No proposal.json in {proposal_dir}")
        return cls.from_dict(json.loads(path.read_text(encoding="utf-8")))


def new_proposal_id() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H-%M-%S")

"""Research inbox — unprocessed markdown and PDF sources."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from src.gearbox_analyst.capabilities.knowledge_compile.manifest import KnowledgeManifest
from src.gearbox_analyst.capabilities.knowledge_compile.source_lifecycle import (
    INBOX_EXTENSIONS,
    ensure_research_dirs,
    file_hash,
    list_inbox_files,
)
from src.gearbox_analyst.domain.constants import RESEARCH_INBOX_DIR


@dataclass(frozen=True)
class InboxDocument:
    path: Path
    name: str
    content_hash: str
    file_type: str

    @property
    def is_pdf(self) -> bool:
        return self.file_type == "pdf"


def list_inbox_documents(
    manifest: KnowledgeManifest | None = None,
    *,
    inbox_dir: Path | None = None,
) -> list[InboxDocument]:
    """Return inbox .md/.pdf files awaiting compile (not yet integrated)."""
    manifest = manifest or KnowledgeManifest.load()
    ensure_research_dirs()
    inbox = inbox_dir or RESEARCH_INBOX_DIR
    if not inbox.is_dir():
        return []

    docs: list[InboxDocument] = []
    paths = (
        sorted(p for p in inbox.iterdir() if p.is_file())
        if inbox_dir is not None
        else list_inbox_files()
    )
    for path in paths:
        suffix = path.suffix.lower()
        if suffix not in INBOX_EXTENSIONS:
            continue
        if path.name.lower() == "readme.md":
            continue
        content_hash = file_hash(path)
        if manifest.is_source_integrated(path.name, content_hash):
            continue
        file_type = "pdf" if suffix == ".pdf" else "markdown"
        docs.append(
            InboxDocument(
                path=path,
                name=path.name,
                content_hash=content_hash,
                file_type=file_type,
            )
        )
    return docs

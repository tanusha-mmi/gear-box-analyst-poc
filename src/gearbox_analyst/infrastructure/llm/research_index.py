"""Lightweight research corpus index for narration RAG (no vector DB)."""

from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

from src.gearbox_analyst.domain.constants import RESEARCH_DIR


@dataclass(frozen=True)
class ResearchChunk:
    doc_id: str
    title: str
    section: str
    text: str
    source_ids: tuple[str, ...] = ()


def _tokenize(text: str) -> set[str]:
    return {t for t in re.findall(r"[a-z0-9]+", text.lower()) if len(t) > 2}


def _parse_source_ids(header_line: str) -> tuple[str, ...]:
    match = re.search(r"source_ids:\s*([^\)]+)\)", header_line, re.IGNORECASE)
    if not match:
        return ()
    return tuple(s.strip() for s in match.group(1).split(",") if s.strip())


class ResearchIndex:
    """Keyword-overlap search over markdown research notes."""

    def __init__(self, research_dir: Path | None = None) -> None:
        self.research_dir = research_dir or RESEARCH_DIR
        self._chunks: list[ResearchChunk] = []
        self._load()

    @property
    def chunk_count(self) -> int:
        return len(self._chunks)

    def _load(self) -> None:
        if not self.research_dir.is_dir():
            return

        for path in sorted(self.research_dir.glob("*.md")):
            if path.name.lower() == "readme.md":
                continue
            self._index_file(path)

    def _index_file(self, path: Path) -> None:
        raw = path.read_text(encoding="utf-8")
        lines = raw.splitlines()
        doc_title = path.stem
        source_ids: tuple[str, ...] = ()
        current_section = "Overview"
        buffer: list[str] = []

        def flush() -> None:
            nonlocal buffer
            text = "\n".join(buffer).strip()
            if text:
                self._chunks.append(
                    ResearchChunk(
                        doc_id=path.stem,
                        title=doc_title,
                        section=current_section,
                        text=text,
                        source_ids=source_ids,
                    )
                )
            buffer = []

        for line in lines:
            if line.startswith("# "):
                doc_title = line[2:].strip()
                source_ids = _parse_source_ids(line)
                continue
            if line.startswith("## "):
                flush()
                current_section = line[3:].strip()
                source_ids = _parse_source_ids(line) or source_ids
                continue
            if line.strip().startswith("(source_ids:"):
                source_ids = _parse_source_ids(line)
                continue
            buffer.append(line)
        flush()

    def search(self, query: str, *, top_k: int = 3) -> list[ResearchChunk]:
        if not self._chunks:
            return []

        query_terms = _tokenize(query)
        if not query_terms:
            return []

        scored: list[tuple[int, ResearchChunk]] = []
        for chunk in self._chunks:
            chunk_terms = _tokenize(chunk.text + " " + chunk.title + " " + chunk.section)
            overlap = len(query_terms & chunk_terms)
            if overlap:
                scored.append((overlap, chunk))

        scored.sort(key=lambda row: row[0], reverse=True)
        return [chunk for _, chunk in scored[:top_k]]


_default_index: ResearchIndex | None = None


def get_research_index() -> ResearchIndex:
    global _default_index
    if _default_index is None:
        _default_index = ResearchIndex()
    return _default_index

"""Split full documents into overlapping chunks for multi-pass LLM compile."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class DocumentChunk:
    index: int
    total: int
    line_start: int
    line_end: int
    text: str


def chunk_line_numbered_text(
    text: str,
    max_chars: int,
    *,
    overlap_lines: int = 20,
) -> list[DocumentChunk]:
    """
    Cover the full document in chunks on line boundaries.

    Each chunk after the first repeats ``overlap_lines`` from the prior chunk
    so facts spanning chunk borders are not lost.
    """
    if not text:
        return []
    if len(text) <= max_chars:
        line_start, line_end = _line_range(text)
        return [
            DocumentChunk(
                index=1,
                total=1,
                line_start=line_start,
                line_end=line_end,
                text=text,
            )
        ]

    lines = text.splitlines()
    chunks: list[DocumentChunk] = []
    start = 0

    while start < len(lines):
        end = start
        size = 0
        while end < len(lines):
            line_len = len(lines[end]) + 1
            if size + line_len > max_chars and end > start:
                break
            size += line_len
            end += 1

        chunk_lines = lines[start:end]
        chunk_text = "\n".join(chunk_lines)
        line_start, line_end = _line_range(chunk_text)
        chunks.append(
            DocumentChunk(
                index=len(chunks) + 1,
                total=0,
                line_start=line_start,
                line_end=line_end,
                text=chunk_text,
            )
        )

        if end >= len(lines):
            break
        start = max(start + 1, end - overlap_lines)

    total = len(chunks)
    return [
        DocumentChunk(
            index=chunk.index,
            total=total,
            line_start=chunk.line_start,
            line_end=chunk.line_end,
            text=chunk.text,
        )
        for chunk in chunks
    ]


def _line_range(text: str) -> tuple[int, int]:
    from src.gearbox_analyst.capabilities.knowledge_compile.line_numbered_text import (
        parse_line_ref,
    )

    numbers: list[int] = []
    for line in text.splitlines():
        prefix = line.split(":", 1)[0].strip()
        parsed = parse_line_ref(prefix)
        if parsed is not None:
            numbers.append(parsed)
    if not numbers:
        return (1, 1)
    return (numbers[0], numbers[-1])

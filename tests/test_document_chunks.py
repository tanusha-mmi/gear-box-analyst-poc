"""Tests for full-document chunking."""

from __future__ import annotations

from src.gearbox_analyst.capabilities.knowledge_compile.document_chunks import (
    chunk_line_numbered_text,
)


def test_chunk_covers_entire_document() -> None:
    lines = [f"L{i}: line content number {i}" for i in range(1, 501)]
    text = "\n".join(lines)
    chunks = chunk_line_numbered_text(text, max_chars=2000)
    assert len(chunks) > 1
    assert chunks[0].line_start == 1
    assert chunks[-1].line_end == 500
    combined_lines = set()
    for chunk in chunks:
        for line in chunk.text.splitlines():
            combined_lines.add(line)
    assert len(combined_lines) == 500


def test_small_document_single_chunk() -> None:
    text = "L1: alpha\nL2: beta"
    chunks = chunk_line_numbered_text(text, max_chars=5000)
    assert len(chunks) == 1
    assert chunks[0].text == text

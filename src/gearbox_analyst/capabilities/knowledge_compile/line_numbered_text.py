"""Line-numbered text for source document provenance in compile and reasoning."""

from __future__ import annotations


def annotate_lines(text: str, *, start: int = 1) -> str:
    """Prefix each line with L{n}: for LLM citation and reasoning provenance."""
    lines = text.splitlines()
    return "\n".join(f"L{start + index}: {line}" for index, line in enumerate(lines))


def annotate_pdf_pages(page_chunks: list[str], *, start: int = 1) -> tuple[str, int]:
    """
    Annotate page-extracted PDF text with global line numbers.

    Each page chunk may include a ``--- Page N ---`` header line.
    """
    line_no = start
    annotated_pages: list[str] = []
    for chunk in page_chunks:
        annotated = annotate_lines(chunk, start=line_no)
        annotated_pages.append(annotated)
        line_no += chunk.count("\n") + (1 if chunk else 0)
    return "\n\n".join(annotated_pages), line_no


def parse_line_ref(label: str) -> int | None:
    """Parse ``L42`` or ``42`` into a line number."""
    cleaned = label.strip().upper()
    if cleaned.startswith("L"):
        cleaned = cleaned[1:]
    if cleaned.isdigit():
        return int(cleaned)
    return None


def format_line_ref(line_start: int | None, line_end: int | None = None) -> str:
    """Format line reference for reports."""
    if line_start is None:
        return ""
    if line_end is not None and line_end != line_start:
        return f"lines {line_start}–{line_end}"
    return f"line {line_start}"

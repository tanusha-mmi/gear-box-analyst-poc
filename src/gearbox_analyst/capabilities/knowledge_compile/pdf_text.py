"""Extract plain text from inbox PDFs for LLM knowledge compile."""

from __future__ import annotations

from pathlib import Path

from src.gearbox_analyst.capabilities.knowledge_compile.line_numbered_text import (
    annotate_pdf_pages,
)

# Defaults when not using --full-document (single-call compile)
MAX_PDF_PAGES = 60
MAX_PDF_CHARS = 120_000
GROQ_MAX_PDF_PAGES = 12
GROQ_MAX_PDF_CHARS = 14_000


def extract_pdf_text(
    pdf_path: Path,
    *,
    max_pages: int | None = MAX_PDF_PAGES,
    max_chars: int | None = MAX_PDF_CHARS,
    line_numbers: bool = True,
) -> str:
    """
    Read searchable text from a PDF.

    Pass ``max_pages=None`` and ``max_chars=None`` to extract the entire document
    (used with ``--full-document`` and downstream chunking).
    """
    try:
        from pypdf import PdfReader
    except ImportError as exc:
        raise ImportError(
            "PDF inbox requires pypdf. Install with: pip install pypdf"
        ) from exc

    reader = PdfReader(str(pdf_path))
    all_pages = reader.pages
    pages = all_pages if max_pages is None else all_pages[:max_pages]
    parts: list[str] = []
    total_chars = 0

    for page_number, page in enumerate(pages, start=1):
        text = (page.extract_text() or "").strip()
        if not text:
            continue
        chunk = f"--- Page {page_number} ---\n{text}"
        parts.append(chunk)
        total_chars += len(chunk)
        if max_chars is not None and total_chars >= max_chars:
            break

    if not parts:
        raise ValueError(
            f"No extractable text in {pdf_path.name} "
            "(scanned image PDFs are not supported yet)"
        )

    if line_numbers:
        combined, _ = annotate_pdf_pages(parts)
    else:
        combined = "\n\n".join(parts)

    if max_chars is not None and len(combined) > max_chars:
        combined = combined[:max_chars] + "\n\n[... truncated for LLM context ...]"
    return combined

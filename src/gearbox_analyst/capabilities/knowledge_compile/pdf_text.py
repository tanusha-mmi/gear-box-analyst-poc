"""Extract plain text from inbox PDFs for LLM knowledge compile."""

from __future__ import annotations

from pathlib import Path

MAX_PDF_PAGES = 60
MAX_PDF_CHARS = 120_000
GROQ_MAX_PDF_PAGES = 12
GROQ_MAX_PDF_CHARS = 14_000


def extract_pdf_text(
    pdf_path: Path,
    *,
    max_pages: int = MAX_PDF_PAGES,
    max_chars: int = MAX_PDF_CHARS,
) -> str:
    """
    Read searchable text from a PDF, capped for LLM context limits.

    Raises ImportError if pypdf is not installed.
    Raises ValueError if no extractable text is found.
    """
    try:
        from pypdf import PdfReader
    except ImportError as exc:
        raise ImportError(
            "PDF inbox requires pypdf. Install with: pip install pypdf"
        ) from exc

    reader = PdfReader(str(pdf_path))
    parts: list[str] = []
    total_chars = 0

    for page_number, page in enumerate(reader.pages[:max_pages], start=1):
        text = (page.extract_text() or "").strip()
        if not text:
            continue
        chunk = f"--- Page {page_number} ---\n{text}"
        parts.append(chunk)
        total_chars += len(chunk)
        if total_chars >= max_chars:
            break

    if not parts:
        raise ValueError(
            f"No extractable text in {pdf_path.name} "
            "(scanned image PDFs are not supported yet)"
        )

    combined = "\n\n".join(parts)
    if len(combined) > max_chars:
        combined = combined[:max_chars] + "\n\n[... truncated for LLM context ...]"
    return combined

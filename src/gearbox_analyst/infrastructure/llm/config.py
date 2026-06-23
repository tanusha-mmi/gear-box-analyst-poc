"""LLM provider configuration (Ollama default; Groq/OpenAI optional fallbacks)."""

from __future__ import annotations

import os
from dataclasses import dataclass

OLLAMA_CLOUD_BASE_URL = "https://ollama.com/v1"
OLLAMA_LOCAL_BASE_URL = "http://localhost:11434/v1"
OLLAMA_LOCAL_API_KEY = "ollama"  # required by OpenAI client; ignored by Ollama
OLLAMA_CLOUD_DEFAULT_MODEL = "gpt-oss:20b"  # ollama.com API; list via GET /api/tags
OLLAMA_LOCAL_DEFAULT_MODEL = "llama3.3"
OLLAMA_DEFAULT_MODEL = OLLAMA_LOCAL_DEFAULT_MODEL  # backward compat alias

GROQ_DEFAULT_BASE_URL = "https://api.groq.com/openai/v1"
GROQ_DEFAULT_MODEL = "llama-3.3-70b-versatile"
OPENAI_DEFAULT_MODEL = "gpt-4o-mini"


@dataclass(frozen=True)
class LLMConfig:
    provider: str
    api_key: str
    base_url: str | None
    model: str

    @property
    def available(self) -> bool:
        if self.api_key:
            return True
        if self.provider == "ollama" and self._is_local_base_url:
            return True
        return False

    @property
    def _is_local_base_url(self) -> bool:
        url = (self.base_url or "").lower()
        return "localhost" in url or "127.0.0.1" in url


def _is_local_ollama_url(base_url: str) -> bool:
    url = base_url.lower()
    return "localhost" in url or "127.0.0.1" in url


def resolve_llm_config(model: str | None = None) -> LLMConfig:
    """
    Resolve API credentials and model from environment.

    Priority when ``ANALYST_LLM_PROVIDER`` is unset:
    1. ``OLLAMA_API_KEY`` → Ollama Cloud (https://ollama.com/v1)
    2. ``GROQ_API_KEY`` → Groq
    3. ``OPENAI_API_KEY`` → OpenAI
    4. Ollama local (http://localhost:11434/v1)
    """
    ollama_key = os.environ.get("OLLAMA_API_KEY", "").strip()
    groq_key = os.environ.get("GROQ_API_KEY", "").strip()
    openai_key = os.environ.get("OPENAI_API_KEY", "").strip()
    provider = os.environ.get("ANALYST_LLM_PROVIDER", "").strip().lower()

    if not provider:
        if ollama_key:
            provider = "ollama"
        elif groq_key:
            provider = "groq"
        elif openai_key:
            provider = "openai"
        else:
            provider = "ollama"

    if provider == "openai":
        api_key = openai_key
        base_url = os.environ.get("OPENAI_BASE_URL") or None
        default_model = OPENAI_DEFAULT_MODEL
    elif provider == "groq":
        api_key = groq_key
        base_url = os.environ.get("GROQ_BASE_URL", GROQ_DEFAULT_BASE_URL)
        default_model = GROQ_DEFAULT_MODEL
    else:
        provider = "ollama"
        base_url = os.environ.get("OLLAMA_BASE_URL", "").strip()
        if not base_url:
            base_url = OLLAMA_CLOUD_BASE_URL if ollama_key else OLLAMA_LOCAL_BASE_URL
        if ollama_key:
            api_key = ollama_key
        elif _is_local_ollama_url(base_url):
            api_key = OLLAMA_LOCAL_API_KEY
        else:
            api_key = ""
        use_cloud = bool(ollama_key) or not _is_local_ollama_url(base_url)
        default_model = (
            OLLAMA_CLOUD_DEFAULT_MODEL if use_cloud else OLLAMA_LOCAL_DEFAULT_MODEL
        )

    env_model = os.environ.get("ANALYST_LLM_MODEL", "").strip()
    resolved_model = model or env_model or default_model
    return LLMConfig(
        provider=provider,
        api_key=api_key,
        base_url=base_url,
        model=resolved_model,
    )


def llm_configured() -> bool:
    return resolve_llm_config().available


def missing_llm_key_message() -> str:
    return (
        "Set OLLAMA_API_KEY in .env for Ollama Cloud (https://ollama.com/settings/keys), "
        "or run Ollama locally on http://localhost:11434. See .env.example."
    )


def compile_context_limits(*, full_document: bool = False) -> tuple[int, int]:
    """
    Return (max_document_or_chunk_chars, max_user_prompt_chars) for knowledge compile.

    When ``full_document`` is True the full PDF/markdown is extracted first, then
    split into chunks of ``max_document_or_chunk_chars`` for sequential LLM calls
    so no content is dropped.
    """
    if full_document or os.environ.get("KNOWLEDGE_COMPILE_FULL_DOCUMENT", "").strip() in (
        "1",
        "true",
        "yes",
    ):
        chunk = int(os.environ.get("KNOWLEDGE_COMPILE_CHUNK_CHARS", "70000"))
        prompt = int(os.environ.get("KNOWLEDGE_COMPILE_MAX_PROMPT_CHARS", "120000"))
        return chunk, prompt

    cfg = resolve_llm_config()
    if cfg.provider == "groq":
        doc = int(os.environ.get("KNOWLEDGE_COMPILE_MAX_DOC_CHARS", "14000"))
        prompt = int(os.environ.get("KNOWLEDGE_COMPILE_MAX_PROMPT_CHARS", "42000"))
        return doc, prompt
    doc = int(os.environ.get("KNOWLEDGE_COMPILE_MAX_DOC_CHARS", "80000"))
    prompt = int(os.environ.get("KNOWLEDGE_COMPILE_MAX_PROMPT_CHARS", "160000"))
    return doc, prompt

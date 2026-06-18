"""Optional LLM integration."""

from src.gearbox_analyst.infrastructure.llm.client import LLMClient
from src.gearbox_analyst.infrastructure.llm.config import (
    OLLAMA_DEFAULT_MODEL,
    llm_configured,
    missing_llm_key_message,
    resolve_llm_config,
)
from src.gearbox_analyst.infrastructure.llm.narrator import (
    build_narration_context,
    format_template_summary,
    generate_executive_narrative,
)
from src.gearbox_analyst.infrastructure.llm.research_index import (
    ResearchIndex,
    get_research_index,
)

__all__ = [
    "OLLAMA_DEFAULT_MODEL",
    "LLMClient",
    "ResearchIndex",
    "build_narration_context",
    "format_template_summary",
    "generate_executive_narrative",
    "get_research_index",
    "llm_configured",
    "missing_llm_key_message",
    "resolve_llm_config",
]

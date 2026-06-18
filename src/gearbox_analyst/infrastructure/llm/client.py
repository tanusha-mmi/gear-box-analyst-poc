"""OpenAI-compatible LLM client (Ollama by default) for planner and narration."""

from __future__ import annotations

import json
from typing import Any

from src.gearbox_analyst.domain.case import ToolCall
from src.gearbox_analyst.infrastructure.llm.config import LLMConfig, resolve_llm_config
from src.gearbox_analyst.tools.schemas import TOOL_DEFINITIONS


class LLMClient:
    def __init__(self, model: str | None = None) -> None:
        self._config: LLMConfig = resolve_llm_config(model)
        self.model = self._config.model
        self.provider = self._config.provider
        self.available = self._config.available

    def _openai_client(self) -> Any:
        from openai import OpenAI

        from src.gearbox_analyst.infrastructure.llm.config import OLLAMA_LOCAL_API_KEY

        api_key = self._config.api_key or OLLAMA_LOCAL_API_KEY
        if self._config.base_url:
            return OpenAI(api_key=api_key, base_url=self._config.base_url)
        return OpenAI(api_key=api_key)

    def propose_tool_call(self, system: str, case_summary: str) -> ToolCall | None:
        if not self.available:
            return None

        try:
            tools = [_to_openai_tool(defn) for defn in TOOL_DEFINITIONS]
            client = self._openai_client()
            response = client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system},
                    {"role": "user", "content": case_summary},
                ],
                tools=tools,
                tool_choice="required",
            )
        except ImportError:
            return None
        except Exception:
            return None

        message = response.choices[0].message
        if not message.tool_calls:
            return None
        tc = message.tool_calls[0]
        args = json.loads(tc.function.arguments or "{}")
        return ToolCall(
            tool_name=tc.function.name,
            arguments=args,
            rationale=message.content or "LLM proposed tool call",
        )

    def complete(
        self,
        system: str,
        user: str,
        *,
        temperature: float = 0.2,
    ) -> str | None:
        """Plain-text completion for narration and knowledge compile."""
        if not self.available:
            return None

        try:
            client = self._openai_client()
            response = client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system},
                    {"role": "user", "content": user},
                ],
                temperature=temperature,
            )
        except ImportError:
            return None

        message = response.choices[0].message
        return (message.content or "").strip() or None


def _to_openai_tool(defn: Any) -> dict[str, Any]:
    properties = {
        p.name: {"type": p.type, "description": p.description}
        for p in defn.parameters
    }
    required = [p.name for p in defn.parameters if p.required]
    return {
        "type": "function",
        "function": {
            "name": defn.name,
            "description": defn.description,
            "parameters": {
                "type": "object",
                "properties": properties,
                "required": required,
            },
        },
    }

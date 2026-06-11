"""OpenAI-compatible LLM client for tool-calling planner."""

from __future__ import annotations

import json
import os
from typing import Any

from src.gearbox_analyst.domain.case import ToolCall
from src.gearbox_analyst.tools.schemas import TOOL_DEFINITIONS


class LLMClient:
    def __init__(self, model: str | None = None) -> None:
        self.model = model or os.environ.get("ANALYST_LLM_MODEL", "gpt-4o-mini")
        self._api_key = os.environ.get("OPENAI_API_KEY", "")
        self.available = bool(self._api_key)

    def propose_tool_call(self, system: str, case_summary: str) -> ToolCall | None:
        if not self.available:
            return None

        try:
            from openai import OpenAI
        except ImportError:
            return None

        tools = [_to_openai_tool(defn) for defn in TOOL_DEFINITIONS]
        client = OpenAI(api_key=self._api_key)
        response = client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": case_summary},
            ],
            tools=tools,
            tool_choice="required",
        )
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
        """Plain-text completion for narration (not tool-calling)."""
        if not self.available:
            return None

        try:
            from openai import OpenAI
        except ImportError:
            return None

        client = OpenAI(api_key=self._api_key)
        response = client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
            temperature=temperature,
        )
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

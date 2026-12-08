# Copyright (c) 2026 G-Lab (Author: Like). Licensed for enrolled students.
"""100-line Zero-Framework ReAct Agent with explicit step budget & tool registry."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any, Callable, Protocol


@dataclass(frozen=True)
class ToolCall:
    call_id: str
    name: str
    arguments: dict[str, Any]


@dataclass(frozen=True)
class ModelTurn:
    """Normalized model decision: either invoke tools or return final answer."""

    thought: str
    tool_calls: list[ToolCall] = field(default_factory=list)
    final_answer: str | None = None


class ChatBackend(Protocol):
    """Minimal LLM backend interface; swap Mock, OpenAI, DeepSeek, or Qwen freely."""

    def chat(self, messages: list[dict[str, Any]], tools: list[dict[str, Any]]) -> ModelTurn: ...


@dataclass(frozen=True)
class ToolSpec:
    name: str
    description: str
    parameters: dict[str, Any]
    handler: Callable[..., Any]

    def to_openai_schema(self) -> dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": self.parameters,
            },
        }


class ToolRegistry:
    """Explicit whitelist registry: the model can ONLY invoke registered tools."""

    def __init__(self) -> None:
        self._tools: dict[str, ToolSpec] = {}

    def register(self, spec: ToolSpec) -> None:
        self._tools[spec.name] = spec

    def schemas(self) -> list[dict[str, Any]]:
        return [spec.to_openai_schema() for spec in self._tools.values()]

    def execute(self, call: ToolCall) -> str:
        spec = self._tools.get(call.name)
        if spec is None:
            return json.dumps({"ok": False, "error": f"Unknown tool: {call.name}"}, ensure_ascii=False)
        try:
            result = spec.handler(**call.arguments)
            return json.dumps({"ok": True, "result": result}, ensure_ascii=False)
        except Exception as exc:
            return json.dumps(
                {"ok": False, "error": f"{type(exc).__name__}: {exc}"}, ensure_ascii=False
            )


@dataclass(frozen=True)
class AgentRunResult:
    answer: str
    steps_used: int
    stopped_reason: str  # "completed" | "max_steps_exceeded"
    trace: list[dict[str, Any]]


def run_react_agent(
    user_query: str,
    *,
    backend: ChatBackend,
    registry: ToolRegistry,
    system_prompt: str = "You are a precise enterprise assistant. Use tools when needed.",
    max_steps: int = 6,
) -> AgentRunResult:
    """Core zero-framework ReAct loop: Observe -> Think -> Act -> Observe."""
    messages: list[dict[str, Any]] = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_query},
    ]
    tool_schemas = registry.schemas()
    trace: list[dict[str, Any]] = []

    for step in range(1, max_steps + 1):
        turn = backend.chat(messages, tool_schemas)
        trace.append(
            {
                "step": step,
                "thought": turn.thought,
                "tool_calls": [c.name for c in turn.tool_calls],
                "final_answer": turn.final_answer,
            }
        )

        if turn.final_answer is not None and not turn.tool_calls:
            messages.append({"role": "assistant", "content": turn.final_answer})
            return AgentRunResult(
                answer=turn.final_answer,
                steps_used=step,
                stopped_reason="completed",
                trace=trace,
            )

        messages.append(
            {
                "role": "assistant",
                "content": turn.thought,
                "tool_calls": [
                    {"id": c.call_id, "name": c.name, "arguments": c.arguments}
                    for c in turn.tool_calls
                ],
            }
        )
        for call in turn.tool_calls:
            observation = registry.execute(call)
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": call.call_id,
                    "name": call.name,
                    "content": observation,
                }
            )

    return AgentRunResult(
        answer="任务已达到最大步数预算，已安全中止并等待人工接管。",
        steps_used=max_steps,
        stopped_reason="max_steps_exceeded",
        trace=trace,
    )

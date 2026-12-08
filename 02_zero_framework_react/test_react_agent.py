# Copyright (c) 2026 G-Lab (Author: Like). Licensed for enrolled students.
"""Unit tests for the zero-framework ReAct Agent."""

from __future__ import annotations

import json
from typing import Any

from react_agent import ModelTurn, ToolCall, ToolRegistry, ToolSpec, run_react_agent


class ScriptedChatBackend:
    """Replays scripted ModelTurn objects and captures message history for assertions."""

    def __init__(self, turns: list[ModelTurn]) -> None:
        self._turns = list(turns)
        self.recorded_messages: list[list[dict[str, Any]]] = []

    def chat(self, messages: list[dict[str, Any]], tools: list[dict[str, Any]]) -> ModelTurn:
        self.recorded_messages.append([dict(m) for m in messages])
        return self._turns.pop(0)


def _build_registry() -> ToolRegistry:
    registry = ToolRegistry()
    registry.register(
        ToolSpec(
            name="get_order_amount",
            description="Fetch order amount in CNY by order ID.",
            parameters={
                "type": "object",
                "properties": {"order_id": {"type": "string"}},
                "required": ["order_id"],
            },
            handler=lambda order_id: {"ORD-101": 1200.0, "ORD-202": 3500.0}[order_id],
        )
    )
    registry.register(
        ToolSpec(
            name="calc_tax",
            description="Calculate tax amount given amount and rate.",
            parameters={
                "type": "object",
                "properties": {
                    "amount": {"type": "number"},
                    "rate": {"type": "number"},
                },
                "required": ["amount", "rate"],
            },
            handler=lambda amount, rate: round(amount * rate, 2),
        )
    )
    return registry


def test_multi_step_tool_calling_completes() -> None:
    backend = ScriptedChatBackend(
        [
            ModelTurn(
                thought="Need to query order ORD-101 amount first.",
                tool_calls=[ToolCall("call_1", "get_order_amount", {"order_id": "ORD-101"})],
            ),
            ModelTurn(
                thought="Got 1200.0, now calculate 6% VAT.",
                tool_calls=[ToolCall("call_2", "calc_tax", {"amount": 1200.0, "rate": 0.06})],
            ),
            ModelTurn(
                thought="All observations collected.",
                final_answer="订单 ORD-101 金额 1200.0 元，6% 税额为 72.0 元。",
            ),
        ]
    )

    result = run_react_agent(
        "查询 ORD-101 金额并计算 6% 税额",
        backend=backend,
        registry=_build_registry(),
        max_steps=5,
    )
    assert result.stopped_reason == "completed"
    assert result.steps_used == 3
    assert "72.0" in result.answer
    # Verify tool observation was fed back into messages before final step
    last_msgs = backend.recorded_messages[-1]
    tool_msgs = [m for m in last_msgs if m["role"] == "tool"]
    assert len(tool_msgs) == 2
    assert json.loads(tool_msgs[1]["content"]) == {"ok": True, "result": 72.0}


def test_unknown_tool_and_runtime_error_fed_back_gracefully() -> None:
    backend = ScriptedChatBackend(
        [
            ModelTurn(
                thought="Try calling a hallucinated tool.",
                tool_calls=[ToolCall("call_bad", "delete_database", {})],
            ),
            ModelTurn(
                thought="Tool does not exist, fallback to safe answer.",
                final_answer="该操作未授权，已拒绝执行。",
            ),
        ]
    )

    result = run_react_agent("删库", backend=backend, registry=_build_registry(), max_steps=4)
    assert result.stopped_reason == "completed"
    assert result.steps_used == 2
    tool_obs = json.loads(backend.recorded_messages[-1][-1]["content"])
    assert tool_obs["ok"] is False
    assert "Unknown tool" in tool_obs["error"]


def test_step_budget_stops_infinite_loop() -> None:
    infinite_turns = [
        ModelTurn(
            thought=f"Looping step {i}",
            tool_calls=[ToolCall(f"c_{i}", "get_order_amount", {"order_id": "ORD-101"})],
        )
        for i in range(10)
    ]
    backend = ScriptedChatBackend(infinite_turns)

    result = run_react_agent(
        "不断查订单", backend=backend, registry=_build_registry(), max_steps=3
    )
    assert result.stopped_reason == "max_steps_exceeded"
    assert result.steps_used == 3
    assert len(result.trace) == 3

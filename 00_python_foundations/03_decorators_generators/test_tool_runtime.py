# Copyright (c) 2026 G-Lab (Author: Like). Licensed for enrolled students.
"""Unit tests for Lesson 0.3 decorator, context manager, and generator."""

from __future__ import annotations

import pytest

from tool_runtime import TOOL_REGISTRY, calc_refund, stream_tokens, trace_span


def test_agent_tool_registers_and_succeeds() -> None:
    assert "calc_refund" in TOOL_REGISTRY
    res = calc_refund(1000.0, fee_rate=0.05)
    assert res.ok is True
    assert res.data == 950.0
    assert res.error is None


def test_agent_tool_contains_exception_without_crashing() -> None:
    res = calc_refund(-50.0)
    assert res.ok is False
    assert res.error is not None and "ValueError" in res.error


def test_trace_span_records_error_even_on_exception() -> None:
    spans: list[dict] = []
    with pytest.raises(RuntimeError):
        with trace_span("llm_call", spans):
            raise RuntimeError("upstream 504")
    assert len(spans) == 1
    assert spans[0]["span"] == "llm_call"
    assert spans[0]["status"] == "error"


def test_stream_tokens_reconstructs_full_text() -> None:
    chunks = list(stream_tokens("守住每一层边界", chunk_size=3))
    assert chunks == ["守住每", "一层边", "界"]
    assert "".join(chunks) == "守住每一层边界"

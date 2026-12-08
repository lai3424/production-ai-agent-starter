# Copyright (c) 2026 G-Lab (Author: Like). Licensed for enrolled students.
"""Parametrized zero-key pytest suite for Lesson 0.6 structured redaction logger."""

from __future__ import annotations

import json

import pytest

from safe_logger import format_structured_log, redact_text


@pytest.mark.parametrize(
    ("raw", "expected_snippet", "forbidden_snippet"),
    [
        ("Authorization: Bearer sk-prod-1234567890", "sk-pro***", "1234567890"),
        ("客户联系电话 13812345678 申请加急", "138****5678", "13812345678"),
        ("普通工单查询 ORD-2031", "ORD-2031", "sk-"),
    ],
)
def test_redact_text_parametrized(
    raw: str, expected_snippet: str, forbidden_snippet: str
) -> None:
    out = redact_text(raw)
    assert expected_snippet in out
    assert forbidden_snippet not in out


def test_format_structured_log_emits_valid_utf8_json() -> None:
    line = format_structured_log(
        "tool_called",
        trace_id="tr-001",
        phone="联系 13987654321",
        api_key="sk-live-abcdef123456",
        latency_ms=42.5,
    )
    parsed = json.loads(line)
    assert parsed["event"] == "tool_called"
    assert parsed["trace_id"] == "tr-001"
    assert parsed["phone"] == "联系 139****4321"
    assert parsed["api_key"] == "sk-liv***"
    assert parsed["latency_ms"] == 42.5

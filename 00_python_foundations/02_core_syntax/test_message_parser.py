# Copyright (c) 2026 G-Lab (Author: Like). Licensed for enrolled students.
"""Unit tests for Lesson 0.2 core syntax utilities."""

from __future__ import annotations

from pathlib import Path

from message_parser import (
    append_jsonl,
    build_extraction_prompt,
    extract_assistant_text,
    filter_rag_chunks,
    load_jsonl,
)


def test_extract_assistant_text_handles_valid_and_missing_fields() -> None:
    ok = {"choices": [{"message": {"role": "assistant", "content": "  批准出差  "}}]}
    assert extract_assistant_text(ok) == "批准出差"
    assert extract_assistant_text({}) is None
    assert extract_assistant_text({"choices": [{"message": {"content": None}}]}) is None


def test_filter_rag_chunks_keeps_high_score_items() -> None:
    chunks = [
        {"id": "doc_1", "score": 0.91, "text": "保修 24 个月"},
        {"id": "doc_2", "score": 0.40, "text": "无关信息"},
        {"id": "doc_3", "score": 0.82, "text": "进水不保修"},
    ]
    assert filter_rag_chunks(chunks, min_score=0.75) == [
        "[doc_1] 保修 24 个月",
        "[doc_3] 进水不保修",
    ]


def test_build_extraction_prompt_dedents_and_escapes_json() -> None:
    prompt = build_extraction_prompt("星辰科技", ["[doc_1] 营收 1200 万"])
    assert prompt.startswith("你是专业的财务抽取助手")
    assert '{"company": "星辰科技", "revenue_cny": 0, "has_evidence": true}' in prompt


def test_jsonl_roundtrip_preserves_chinese(tmp_path: Path) -> None:
    log_file = tmp_path / "logs" / "session.jsonl"
    append_jsonl(log_file, {"step": 1, "action": "查询工单", "ok": True})
    append_jsonl(log_file, {"step": 2, "action": "人工审批", "ok": True})

    raw_text = log_file.read_text(encoding="utf-8")
    assert "查询工单" in raw_text  # ensure_ascii=False verified

    records = load_jsonl(log_file)
    assert len(records) == 2
    assert records[1]["action"] == "人工审批"

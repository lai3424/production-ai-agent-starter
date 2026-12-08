# Copyright (c) 2026 G-Lab (Author: Like). Licensed for enrolled students.
"""Lesson 0.2: Agent-oriented Python core syntax (safe dict parsing, comprehensions, f-strings, JSONL)."""

from __future__ import annotations

import json
from pathlib import Path
from textwrap import dedent
from typing import Any


def extract_assistant_text(raw_response: dict[str, Any]) -> str | None:
    """Safely extract assistant text from an OpenAI-compatible response dict."""
    choices = raw_response.get("choices") or []
    if not choices:
        return None
    message = choices[0].get("message") or {}
    content = message.get("content")
    if isinstance(content, str) and content.strip():
        return content.strip()
    return None


def filter_rag_chunks(chunks: list[dict[str, Any]], min_score: float = 0.75) -> list[str]:
    """Filter low-score RAG chunks and format them with citation IDs."""
    return [
        f"[{c['id']}] {c['text']}"
        for c in chunks
        if float(c.get("score", 0.0)) >= min_score and c.get("id") and c.get("text")
    ]


def build_extraction_prompt(company: str, context_lines: list[str]) -> str:
    """Build a clean, dedented extraction prompt with escaped JSON example braces."""
    joined_ctx = "\n".join(context_lines)
    return dedent(f"""\
        你是专业的财务抽取助手，只根据下方资料提取 {company} 的关键指标。
        如果资料中未提及，请将字段置为 null，严禁编造。

        必须严格返回如下 JSON 格式：
        {{"company": "{company}", "revenue_cny": 0, "has_evidence": true}}

        参考资料：
        {joined_ctx}
    """)


def append_jsonl(log_path: Path, record: dict[str, Any]) -> None:
    """Append one UTF-8 JSON line without escaping Chinese characters."""
    log_path.parent.mkdir(parents=True, exist_ok=True)
    line = json.dumps(record, ensure_ascii=False)
    with log_path.open("a", encoding="utf-8") as f:
        f.write(line + "\n")


def load_jsonl(log_path: Path) -> list[dict[str, Any]]:
    """Read all non-empty JSON lines from a UTF-8 JSONL file."""
    if not log_path.exists():
        return []
    lines = log_path.read_text(encoding="utf-8").splitlines()
    return [json.loads(line) for line in lines if line.strip()]

# Copyright (c) 2026 G-Lab (Author: Like). Licensed for enrolled students.
"""Lesson 0.6: Structured JSON logger with automatic secret & PII redaction."""

from __future__ import annotations

import json
import re
from typing import Any

_KEY_RE = re.compile(r"(sk-[A-Za-z0-9_\-]{8,})")
_PHONE_RE = re.compile(r"\b(1[3-9]\d)\d{4}(\d{4})\b")


def redact_text(text: str) -> str:
    """Mask API keys and Chinese mobile numbers before logs leave the process."""
    masked = _KEY_RE.sub(lambda m: f"{m.group(1)[:6]}***", text)
    masked = _PHONE_RE.sub(r"\1****\2", masked)
    return masked


def format_structured_log(event: str, *, trace_id: str, **fields: Any) -> str:
    """Serialize a structured log event with automatic redaction on string values."""
    safe_fields = {
        k: redact_text(v) if isinstance(v, str) else v
        for k, v in fields.items()
    }
    payload = {"event": event, "trace_id": trace_id, **safe_fields}
    return json.dumps(payload, ensure_ascii=False)

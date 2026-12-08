# Copyright (c) 2026 G-Lab (Author: Like). Licensed for enrolled students.
"""Lesson 0.3: Mini @agent_tool decorator, trace_span context manager, and streaming generator."""

from __future__ import annotations

from contextlib import contextmanager
from dataclasses import dataclass
from functools import wraps
import time
from typing import Any, Callable, Iterator


@dataclass(frozen=True)
class ToolResult:
    tool_name: str
    ok: bool
    data: Any = None
    error: str | None = None
    latency_ms: float = 0.0


TOOL_REGISTRY: dict[str, Callable[..., ToolResult]] = {}


def agent_tool(name: str | None = None) -> Callable[[Callable[..., Any]], Callable[..., ToolResult]]:
    """Register a tool function with automatic timing and exception containment."""
    def decorator(func: Callable[..., Any]) -> Callable[..., ToolResult]:
        tool_name = name or func.__name__

        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> ToolResult:
            start = time.perf_counter()
            try:
                output = func(*args, **kwargs)
                elapsed = round((time.perf_counter() - start) * 1000, 2)
                return ToolResult(tool_name=tool_name, ok=True, data=output, latency_ms=elapsed)
            except Exception as exc:
                elapsed = round((time.perf_counter() - start) * 1000, 2)
                return ToolResult(
                    tool_name=tool_name,
                    ok=False,
                    error=f"{type(exc).__name__}: {exc}",
                    latency_ms=elapsed,
                )

        TOOL_REGISTRY[tool_name] = wrapper
        return wrapper

    return decorator


@contextmanager
def trace_span(span_name: str, sink: list[dict[str, Any]]) -> Iterator[None]:
    """Record execution status and latency even if the wrapped block raises."""
    start = time.perf_counter()
    status = "ok"
    try:
        yield
    except Exception:
        status = "error"
        raise
    finally:
        sink.append(
            {
                "span": span_name,
                "status": status,
                "latency_ms": round((time.perf_counter() - start) * 1000, 2),
            }
        )


def stream_tokens(text: str, chunk_size: int = 4) -> Iterator[str]:
    """Yield fixed-size text chunks to simulate LLM streaming output."""
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")
    for idx in range(0, len(text), chunk_size):
        yield text[idx : idx + chunk_size]


@agent_tool()
def calc_refund(order_amount: float, fee_rate: float = 0.05) -> float:
    """Compute net refund amount after deducting handling fee."""
    if order_amount < 0:
        raise ValueError("order_amount cannot be negative")
    return round(order_amount * (1.0 - fee_rate), 2)

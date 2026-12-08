# Copyright (c) 2026 G-Lab (Author: Like). Licensed for enrolled students.
"""Lesson 0.5: Controlled async concurrency (Semaphore + timeout) and async streaming."""

from __future__ import annotations

import asyncio
from dataclasses import dataclass
from typing import AsyncIterator, Awaitable, Callable


@dataclass(frozen=True)
class TaskOutcome:
    name: str
    ok: bool
    value: str | None = None
    error: str | None = None


async def run_tools_concurrently(
    tasks: list[tuple[str, Callable[[], Awaitable[str]]]],
    *,
    max_concurrency: int = 3,
    per_task_timeout_s: float = 2.0,
) -> list[TaskOutcome]:
    """Execute async tool coroutines with bounded concurrency and per-task hard timeout."""
    if max_concurrency <= 0:
        raise ValueError("max_concurrency must be positive")
    semaphore = asyncio.Semaphore(max_concurrency)

    async def _run_one(name: str, fn: Callable[[], Awaitable[str]]) -> TaskOutcome:
        async with semaphore:
            try:
                async with asyncio.timeout(per_task_timeout_s):
                    val = await fn()
                return TaskOutcome(name=name, ok=True, value=val)
            except TimeoutError:
                return TaskOutcome(name=name, ok=False, error=f"timeout>{per_task_timeout_s}s")
            except Exception as exc:
                return TaskOutcome(name=name, ok=False, error=f"{type(exc).__name__}: {exc}")

    return list(await asyncio.gather(*(_run_one(name, fn) for name, fn in tasks)))


async def async_stream_tokens(tokens: list[str], delay_s: float = 0.005) -> AsyncIterator[str]:
    """Simulate an async LLM token stream for FastAPI / SSE endpoints."""
    for token in tokens:
        await asyncio.sleep(delay_s)
        yield token

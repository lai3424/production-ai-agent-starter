# Copyright (c) 2026 G-Lab (Author: Like). Licensed for enrolled students.
"""Unit tests for Lesson 0.5 async concurrency, timeout isolation, and async streaming."""

from __future__ import annotations

import asyncio

from async_runner import async_stream_tokens, run_tools_concurrently


def test_concurrent_runner_isolates_timeout_and_errors() -> None:
    async def fast_order() -> str:
        await asyncio.sleep(0.02)
        return "ORD-2031:paid"

    async def slow_logistics() -> str:
        await asyncio.sleep(0.5)
        return "never"

    async def broken_policy() -> str:
        raise ValueError("index offline")

    outcomes = asyncio.run(
        run_tools_concurrently(
            [
                ("order", fast_order),
                ("logistics", slow_logistics),
                ("policy", broken_policy),
            ],
            max_concurrency=3,
            per_task_timeout_s=0.08,
        )
    )
    by_name = {o.name: o for o in outcomes}
    assert by_name["order"].ok is True and by_name["order"].value == "ORD-2031:paid"
    assert by_name["logistics"].ok is False and "timeout" in (by_name["logistics"].error or "")
    assert by_name["policy"].ok is False and "ValueError" in (by_name["policy"].error or "")


def test_async_stream_tokens_yields_in_order() -> None:
    async def collect() -> str:
        parts: list[str] = []
        async for piece in async_stream_tokens(["守住", "每一层", "边界"], delay_s=0.001):
            parts.append(piece)
        return "".join(parts)

    assert asyncio.run(collect()) == "守住每一层边界"

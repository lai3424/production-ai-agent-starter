# Copyright (c) 2026 G-Lab (Author: Like). Licensed for enrolled students.
"""Lesson 0.4: Pydantic v2 data contracts, TypedDict state, and Protocol decoupling."""

from __future__ import annotations

from typing import Literal, Protocol, TypedDict

from pydantic import BaseModel, Field, ValidationError, model_validator


class RefundOrderContract(BaseModel):
    """Production refund contract with field constraints and cross-field business invariant."""

    order_id: str = Field(..., pattern=r"^ORD-\d{4,}$", description="订单编号，例如 ORD-2031")
    order_amount_cny: float = Field(..., gt=0, description="订单实付总额（人民币）")
    refund_amount_cny: float = Field(..., gt=0, description="申请退款金额（人民币）")
    risk_level: Literal["low", "medium", "high"] = Field(..., description="风险等级")
    reason: str = Field(..., min_length=4, max_length=200, description="退款原因摘要")

    @model_validator(mode="after")
    def check_refund_not_exceed_order(self) -> RefundOrderContract:
        if self.refund_amount_cny > self.order_amount_cny:
            raise ValueError(
                f"退款金额 ({self.refund_amount_cny}) 不能超过订单总额 ({self.order_amount_cny})"
            )
        return self


class AgentState(TypedDict):
    """Lightweight state schema matching LangGraph conventions."""

    user_query: str
    retrieved_docs: list[str]
    step_count: int


class LLMClient(Protocol):
    """Vendor-agnostic LLM protocol enabling zero-key Mock testing."""

    def complete(self, prompt: str) -> str: ...


class MockRefundExtractor:
    """Zero-key mock client implementing LLMClient via structural subtyping."""

    def __init__(self, payload_json: str) -> None:
        self._payload_json = payload_json

    def complete(self, prompt: str) -> str:
        return self._payload_json


def parse_refund_from_llm(client: LLMClient, prompt: str) -> tuple[RefundOrderContract | None, str | None]:
    """Validate raw LLM JSON against RefundOrderContract; return structured repair hint on failure."""
    raw = client.complete(prompt)
    try:
        return RefundOrderContract.model_validate_json(raw), None
    except ValidationError as exc:
        return None, f"契约校验失败，请修正以下字段后重新输出 JSON：{exc.errors()[0]['msg']}"

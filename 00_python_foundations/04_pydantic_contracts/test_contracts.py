# Copyright (c) 2026 G-Lab (Author: Like). Licensed for enrolled students.
"""Unit tests for Lesson 0.4 Pydantic v2 contracts and Protocol decoupling."""

from __future__ import annotations

import json

from contracts import MockRefundExtractor, RefundOrderContract, parse_refund_from_llm


def test_valid_refund_contract_passes() -> None:
    payload = json.dumps(
        {
            "order_id": "ORD-2031",
            "order_amount_cny": 1200.0,
            "refund_amount_cny": 500.0,
            "risk_level": "low",
            "reason": "商品运输破损申请部分退款",
        },
        ensure_ascii=False,
    )
    order, err = parse_refund_from_llm(MockRefundExtractor(payload), "extract")
    assert err is None
    assert order is not None
    assert order.order_id == "ORD-2031"
    assert order.refund_amount_cny == 500.0


def test_refund_exceeding_order_is_blocked_with_repair_hint() -> None:
    payload = json.dumps(
        {
            "order_id": "ORD-2032",
            "order_amount_cny": 500.0,
            "refund_amount_cny": 800.0,
            "risk_level": "high",
            "reason": "超额退款异常测试",
        },
        ensure_ascii=False,
    )
    order, err = parse_refund_from_llm(MockRefundExtractor(payload), "extract")
    assert order is None
    assert err is not None and "不能超过订单总额" in err


def test_model_json_schema_exports_required_fields() -> None:
    schema = RefundOrderContract.model_json_schema()
    assert "properties" in schema
    assert set(schema["required"]) >= {"order_id", "order_amount_cny", "refund_amount_cny", "risk_level", "reason"}

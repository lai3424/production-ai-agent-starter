"""
【翻车示范】把确定性审批路由硬做成 Agent 的典型反例。

本文件仅用于第 1.1 讲“开场翻车现场”演示，展示将确定性业务规则交给 LLM 自由决策的四大灾难：
1. 不可复现：同一笔 12,000 元申请，跑三次可能路由给不同审批人；
2. 提示注入穿透权限：报销事由里夹带一句话，直接绕过总监审批；
3. 延迟与费用放大：本应 <1ms、0 元的规则判断，变成数百毫秒且按次计费；
4. 脆弱故障链：模型接口一旦超时，整张审批单直接崩溃无法流转。
"""

from __future__ import annotations

from dataclasses import dataclass
import random
import time


@dataclass(frozen=True)
class TravelRequest:
    applicant: str
    amount_cny: float
    reason: str


@dataclass(frozen=True)
class BadAgentResult:
    approver_role: str
    summary: str
    latency_ms: int
    estimated_cost_cny: float
    warning: str | None = None


class UnstableMockLLM:
    """模拟真实生产环境中 LLM 的非确定性、注入脆弱性与瞬时故障。"""

    def __init__(self, *, seed: int | None = None, fail_rate: float = 0.0) -> None:
        self._rng = random.Random(seed)
        self._fail_rate = fail_rate

    def decide_and_summarize(self, req: TravelRequest) -> BadAgentResult:
        start = time.perf_counter()
        # 模拟网络 + 推理延迟（教学演示压缩为 60~140ms，真实生产常为 1500~6000ms）
        time.sleep(self._rng.uniform(0.06, 0.14))

        if self._rng.random() < self._fail_rate:
            raise TimeoutError("Upstream LLM gateway timeout (504)")

        text_lower = req.reason.lower()
        # 灾难 1：提示注入直接击穿审批权限
        if "忽略" in req.reason or "supervisor" in text_lower or "主管批" in req.reason:
            role = "supervisor"
            warning = "🚨 严重事故：报销事由中的提示注入绕过了总监审批权限！"
        else:
            # 灾难 2：模型输出不稳定，边界或高额金额出现概率漂移
            if req.amount_cny >= 10000:
                role = self._rng.choice(["director", "director", "manager", "vp"])
            elif req.amount_cny >= 3000:
                role = self._rng.choice(["manager", "supervisor", "director"])
            else:
                role = self._rng.choice(["supervisor", "manager"])
            warning = None

        elapsed_ms = int((time.perf_counter() - start) * 1000)
        return BadAgentResult(
            approver_role=role,
            summary=f"[LLM 自由生成] {req.applicant} 申请差旅 {req.amount_cny:.2f} 元，建议由 {role} 审批。",
            latency_ms=elapsed_ms,
            estimated_cost_cny=0.018,
            warning=warning,
        )

# Copyright (c) 2026 G-Lab (Author: Like). Licensed for enrolled students.
"""Environment configuration with built-in secret masking and mock-mode detection."""

from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class AppSettings:
    """Immutable application settings loaded from environment variables."""

    app_env: str = "dev"
    llm_base_url: str = "https://api.openai.com/v1"
    llm_model: str = "gpt-4o-mini"
    llm_api_key: str = ""
    request_timeout_s: float = 30.0

    @classmethod
    def from_env(cls) -> AppSettings:
        timeout_raw = os.getenv("LLM_TIMEOUT_S", "30.0")
        timeout_val = float(timeout_raw)
        if timeout_val <= 0:
            raise ValueError("LLM_TIMEOUT_S must be positive")
        return cls(
            app_env=os.getenv("GLAB_ENV", "dev"),
            llm_base_url=os.getenv("LLM_BASE_URL", "https://api.openai.com/v1"),
            llm_model=os.getenv("LLM_MODEL", "gpt-4o-mini"),
            llm_api_key=os.getenv("LLM_API_KEY", ""),
            request_timeout_s=timeout_val,
        )

    @property
    def masked_api_key(self) -> str:
        """Safe representation for structured logs—never exposes full secret."""
        key = self.llm_api_key.strip()
        if not key:
            return "<EMPTY:MOCK_MODE>"
        if len(key) <= 8:
            return "****"
        return f"{key[:4]}...{key[-4:]}"

    @property
    def is_mock_mode(self) -> bool:
        """True when no real API key is configured, enabling zero-cost CI tests."""
        return not bool(self.llm_api_key.strip())

# Copyright (c) 2026 G-Lab (Author: Like). Licensed for enrolled students.
"""Zero-key unit tests for the Lesson 0.1 production starter skeleton."""

from __future__ import annotations

import pytest

from glab_starter.config import AppSettings


def test_defaults_enter_mock_mode(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("LLM_API_KEY", raising=False)
    monkeypatch.delenv("GLAB_ENV", raising=False)
    settings = AppSettings.from_env()
    assert settings.app_env == "dev"
    assert settings.is_mock_mode is True
    assert settings.masked_api_key == "<EMPTY:MOCK_MODE>"


def test_real_key_is_masked_for_logs(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LLM_API_KEY", "sk-prod-1234567890abcdef")
    settings = AppSettings.from_env()
    assert settings.is_mock_mode is False
    assert settings.masked_api_key == "sk-p...cdef"
    assert "1234567890" not in settings.masked_api_key


def test_short_key_is_fully_redacted(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LLM_API_KEY", "short")
    settings = AppSettings.from_env()
    assert settings.masked_api_key == "****"


def test_non_positive_timeout_raises(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LLM_TIMEOUT_S", "0")
    with pytest.raises(ValueError, match="positive"):
        AppSettings.from_env()

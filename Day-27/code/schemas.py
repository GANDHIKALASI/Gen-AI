"""Day 27: Strict Pydantic request and response schemas."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field, field_validator  # type: ignore[import-not-found]


class ChatRequest(BaseModel):
    """Validated incoming chat request payload."""

    prompt: str = Field(..., min_length=3, max_length=2000, description="User prompt")
    model: Literal["gemini-2.5-flash", "claude-sonnet", "gpt-4o-mini"] = "gemini-2.5-flash"
    temperature: float = Field(0.2, ge=0.0, le=2.0)
    max_tokens: int = Field(256, ge=1, le=4096)

    @field_validator("prompt")
    @classmethod
    def prompt_must_not_be_blank(cls, value: str) -> str:
        """Strip whitespace and reject blank prompts."""
        cleaned = value.strip()
        if len(cleaned) < 3:
            raise ValueError("prompt must contain at least 3 non-space characters")
        return cleaned


class ChatResponse(BaseModel):
    """Strict public response schema (strips internal backend fields)."""

    model: str
    answer: str
    tokens_used: int = Field(..., ge=0)

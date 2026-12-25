"""OOP LLMClient demonstrating list, dict, tuple, set, and custom exceptions."""

from __future__ import annotations

from .exceptions import BudgetExceededError, EmptyPromptError, UnsupportedModelError

SUPPORTED_MODELS: set[str] = {"gemini-2.5-flash", "gpt-4o-mini", "claude-haiku"}


class LLMClient:
    """Small stateful client tracking history, token budget, and usage stats."""

    def __init__(self, model: str = "gemini-2.5-flash", max_budget_tokens: int = 100) -> None:
        if model not in SUPPORTED_MODELS:
            raise UnsupportedModelError(
                f"Model {model!r} is not supported. Choose from {sorted(SUPPORTED_MODELS)}"
            )
        self.model: str = model
        self.max_budget_tokens: int = max_budget_tokens
        self.history: list[dict[str, str]] = []
        self.token_turns: list[tuple[int, int]] = []
        self.usage: dict[str, int] = {"calls": 0, "total_tokens": 0}

    def ask(self, prompt: str) -> str:
        """Validate prompt & budget, record turn, and return simulated reply."""
        cleaned = prompt.strip()
        if not cleaned:
            raise EmptyPromptError("Prompt cannot be empty.")

        in_tokens = max(5, len(cleaned.split()) * 2)
        out_tokens = 12
        projected = self.usage["total_tokens"] + in_tokens + out_tokens
        if projected > self.max_budget_tokens:
            raise BudgetExceededError(
                f"Projected {projected} tokens exceeds budget of {self.max_budget_tokens}."
            )

        reply = f"[{self.model}] Processed: {cleaned}"
        self.history.append({"role": "user", "content": cleaned})
        self.history.append({"role": "assistant", "content": reply})
        self.token_turns.append((in_tokens, out_tokens))
        self.usage["calls"] += 1
        self.usage["total_tokens"] = projected
        return reply

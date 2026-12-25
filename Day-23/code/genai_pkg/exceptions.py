"""Custom exceptions for the modular GenAI client."""


class EmptyPromptError(ValueError):
    """Raised when the user supplies an empty or whitespace-only prompt."""


class BudgetExceededError(RuntimeError):
    """Raised when an LLM call would exceed the configured token budget."""


class UnsupportedModelError(ValueError):
    """Raised when a caller requests an unsupported model name."""

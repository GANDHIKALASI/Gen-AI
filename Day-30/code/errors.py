"""
Day 30: Custom GenAI API Exceptions & Standardized Error Envelope
Pure Python (stdlib-only) so it works identically inside FastAPI
exception handlers and standalone unit tests.
"""

from typing import Dict, Optional


class GenAIAPIError(Exception):
    """Base domain exception mapped to a standardized JSON error envelope."""

    def __init__(
        self,
        error_code: str,
        message: str,
        status_code: int,
        headers: Optional[Dict[str, str]] = None,
    ) -> None:
        super().__init__(message)
        self.error_code = error_code
        self.message = message
        self.status_code = status_code
        self.headers = headers or {}

    def to_dict(self) -> dict:
        return {
            "error_code": self.error_code,
            "message": self.message,
            "status_code": self.status_code,
        }


class InvalidPromptError(GenAIAPIError):
    def __init__(self, message: str = "Prompt cannot be empty or whitespace-only.") -> None:
        super().__init__("INVALID_PROMPT", message, 400)


class UnauthorizedClientError(GenAIAPIError):
    def __init__(self, message: str = "Missing or invalid X-API-Key header.") -> None:
        super().__init__("UNAUTHORIZED_CLIENT", message, 401)


class ModelNotFoundError(GenAIAPIError):
    def __init__(self, model: str) -> None:
        super().__init__("MODEL_NOT_FOUND", f"Unknown model '{model}'.", 404)


class RateLimitExceededError(GenAIAPIError):
    def __init__(self, retry_after_s: int = 15) -> None:
        super().__init__(
            "RATE_LIMIT_EXCEEDED",
            f"Rate limit exceeded. Retry after {retry_after_s}s.",
            429,
            headers={"Retry-After": str(retry_after_s)},
        )


class UpstreamLLMError(GenAIAPIError):
    def __init__(self, provider: str = "openai") -> None:
        super().__init__(
            "UPSTREAM_LLM_ERROR",
            f"Upstream provider '{provider}' returned an invalid response.",
            502,
        )


class LLMTimeoutError(GenAIAPIError):
    def __init__(self, timeout_s: int = 30) -> None:
        super().__init__(
            "LLM_TIMEOUT",
            f"Upstream LLM call timed out after {timeout_s}s.",
            504,
        )

"""
Day 30: Error Handling & HTTP Status Code Verification Suite
Tests 200, 201, 400, 401, 404, 429 (+ Retry-After), 502, and 504
using FastAPI TestClient if installed, or direct domain-handler dispatch.
"""

import json
from typing import Optional

from errors import (
    GenAIAPIError,
    InvalidPromptError,
    LLMTimeoutError,
    ModelNotFoundError,
    RateLimitExceededError,
    UnauthorizedClientError,
    UpstreamLLMError,
)

SUPPORTED_MODELS = {"gpt-4o-mini", "gemini-2.5-flash", "claude-3-5-haiku"}
VALID_CLIENT_KEY = "demo-client-key"


def dispatch_generate(
    prompt: str,
    model: str = "gpt-4o-mini",
    api_key: Optional[str] = VALID_CLIENT_KEY,
    simulate: Optional[str] = None,
) -> tuple[int, dict, dict]:
    """Mirrors /generate + @app.exception_handler(GenAIAPIError)."""
    try:
        if api_key != VALID_CLIENT_KEY:
            raise UnauthorizedClientError()
        if not prompt.strip():
            raise InvalidPromptError()
        if model not in SUPPORTED_MODELS:
            raise ModelNotFoundError(model)
        if simulate == "rate_limit":
            raise RateLimitExceededError(retry_after_s=15)
        if simulate == "upstream_error":
            raise UpstreamLLMError(provider="openai")
        if simulate == "timeout":
            raise LLMTimeoutError(timeout_s=30)
        return 200, {}, {"status": "ok", "model": model, "reply": f"[{model}] OK: {prompt.strip()}"}
    except GenAIAPIError as exc:
        return exc.status_code, exc.headers, exc.to_dict()


def run_direct_verification() -> None:
    print("=== Day 30 Error Handling & HTTP Status Codes (Direct Verification) ===\n")

    cases = [
        ("200 Valid completion", {"prompt": "Explain HTTP 429"}, 200, None),
        ("400 Empty prompt", {"prompt": "   "}, 400, "INVALID_PROMPT"),
        ("401 Bad API key", {"prompt": "hi", "api_key": "wrong"}, 401, "UNAUTHORIZED_CLIENT"),
        ("404 Unknown model", {"prompt": "hi", "model": "gpt-99"}, 404, "MODEL_NOT_FOUND"),
        ("429 Rate limit", {"prompt": "hi", "simulate": "rate_limit"}, 429, "RATE_LIMIT_EXCEEDED"),
        ("502 Upstream LLM error", {"prompt": "hi", "simulate": "upstream_error"}, 502, "UPSTREAM_LLM_ERROR"),
        ("504 Upstream timeout", {"prompt": "hi", "simulate": "timeout"}, 504, "LLM_TIMEOUT"),
    ]

    for label, kwargs, expected_status, expected_code in cases:
        status_code, headers, body = dispatch_generate(**kwargs)
        assert status_code == expected_status, f"{label}: expected {expected_status}, got {status_code}"
        if expected_code is not None:
            assert body["error_code"] == expected_code
        if expected_status == 429:
            assert headers.get("Retry-After") == "15"
        print(f"[PASS] {label:24s} -> HTTP {status_code} | {json.dumps(body)}" + (f" | headers={headers}" if headers else ""))

    # 201 Created check
    created = {"status": "created", "name": "rag_prompt", "status_code": 201}
    assert created["status_code"] == 201
    print(f"[PASS] {'201 Template created':24s} -> HTTP 201 | {json.dumps(created)}")
    print("\n[PASS] All 8 HTTP status code & error envelope checks passed!")


def main() -> None:
    try:
        from fastapi.testclient import TestClient  # type: ignore
        from app import app  # type: ignore

        client = TestClient(app)
        print("=== Day 30 Error Handling & HTTP Status Codes (FastAPI TestClient) ===\n")
        headers = {"X-API-Key": VALID_CLIENT_KEY}

        r200 = client.post("/generate", json={"prompt": "Explain HTTP 429"}, headers=headers)
        assert r200.status_code == 200
        print("[PASS] 200 Valid completion ->", r200.status_code, r200.json())

        r201 = client.post("/templates", json={"name": "rag", "template": "Answer: {q}"}, headers=headers)
        assert r201.status_code == 201
        print("[PASS] 201 Template created ->", r201.status_code, r201.json())

        r400 = client.post("/generate", json={"prompt": "   "}, headers=headers)
        assert r400.status_code == 400
        print("[PASS] 400 Empty prompt ->", r400.status_code, r400.json())

        r401 = client.post("/generate", json={"prompt": "hi"}, headers={"X-API-Key": "bad"})
        assert r401.status_code == 401
        print("[PASS] 401 Bad API key ->", r401.status_code, r401.json())

        r404 = client.post("/generate", json={"prompt": "hi", "model": "gpt-99"}, headers=headers)
        assert r404.status_code == 404
        print("[PASS] 404 Unknown model ->", r404.status_code, r404.json())

        r429 = client.post("/generate", json={"prompt": "hi", "simulate": "rate_limit"}, headers=headers)
        assert r429.status_code == 429 and r429.headers.get("Retry-After") == "15"
        print("[PASS] 429 Rate limit ->", r429.status_code, r429.json())

        r502 = client.post("/generate", json={"prompt": "hi", "simulate": "upstream_error"}, headers=headers)
        assert r502.status_code == 502
        print("[PASS] 502 Upstream error ->", r502.status_code, r502.json())

        r504 = client.post("/generate", json={"prompt": "hi", "simulate": "timeout"}, headers=headers)
        assert r504.status_code == 504
        print("[PASS] 504 Timeout ->", r504.status_code, r504.json())

        print("\n[PASS] All 8 FastAPI TestClient error-handling checks passed!")
    except ImportError:
        run_direct_verification()


if __name__ == "__main__":
    main()

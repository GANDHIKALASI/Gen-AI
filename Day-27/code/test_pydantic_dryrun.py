"""Day 27: Test valid and invalid inputs against strict Pydantic schemas."""

from __future__ import annotations

import json

ALLOWED_MODELS = {"gemini-2.5-flash", "claude-sonnet", "gpt-4o-mini"}

TEST_CASES: list[tuple[str, dict[str, object]]] = [
    ("Case 1 (Valid)", {"prompt": "Explain Pydantic in 1 line", "temperature": 0.2}),
    ("Case 2 (Blank Prompt)", {"prompt": "   "}),
    ("Case 3 (Temp > 2.0)", {"prompt": "Hello", "temperature": 3.5}),
    ("Case 4 (Bad Model)", {"prompt": "Hello", "model": "bad-llm"}),
    ("Case 5 (Negative Tokens)", {"prompt": "Hello", "max_tokens": -10}),
]


def validate_fallback(payload: dict[str, object]) -> dict[str, object]:
    """Mirror ChatRequest validation rules when pydantic isn't installed globally."""
    prompt = str(payload.get("prompt", "")).strip()
    if len(prompt) < 3 or len(prompt) > 2000:
        raise ValueError("prompt must contain between 3 and 2000 non-space characters")

    model = str(payload.get("model", "gemini-2.5-flash"))
    if model not in ALLOWED_MODELS:
        raise ValueError(f"model must be one of {sorted(ALLOWED_MODELS)}")

    temp = float(payload.get("temperature", 0.2))  # type: ignore[arg-type]
    if not (0.0 <= temp <= 2.0):
        raise ValueError("temperature must be between 0.0 and 2.0")

    max_tokens = int(payload.get("max_tokens", 256))  # type: ignore[arg-type]
    if not (1 <= max_tokens <= 4096):
        raise ValueError("max_tokens must be between 1 and 4096")

    return {"model": model, "prompt": prompt, "temperature": temp, "max_tokens": max_tokens}


def main() -> None:
    """Run all 5 validation test cases and print results."""
    try:
        from schemas import ChatRequest  # type: ignore[import-not-found]
        use_pydantic = True
    except ImportError:
        use_pydantic = False

    mode = "pydantic.BaseModel" if use_pydantic else "schema-mirror-dryrun"
    print(f"=== Day 27: Pydantic Validation Tests ({mode}) ===")

    for label, payload in TEST_CASES:
        try:
            if use_pydantic:
                validated = ChatRequest(**payload).model_dump()  # type: ignore[arg-type]
            else:
                validated = validate_fallback(payload)
            print(f"[200 PASS] {label} -> {json.dumps(validated)}")
        except Exception as exc:
            print(f"[422 FAIL] {label} -> {exc}")


if __name__ == "__main__":
    main()

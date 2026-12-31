"""
Day 29: Verification suite for environment variable loading,
fail-fast validation, secret masking, and .gitignore protection.
"""

import json
import os
from pathlib import Path
import tempfile

from config import Settings, mask_secret


def _clear_test_env() -> None:
    for key in (
        "APP_ENV",
        "OPENAI_API_KEY",
        "GEMINI_API_KEY",
        "DEFAULT_MODEL",
        "REQUEST_TIMEOUT_S",
    ):
        os.environ.pop(key, None)


def main() -> None:
    print("=== Day 29 Environment & API Key Management Verification ===")

    # 1. Valid temporary .env loading + secret masking
    _clear_test_env()
    with tempfile.TemporaryDirectory() as tmpdir:
        temp_env = Path(tmpdir) / ".env"
        temp_env.write_text(
            "\n".join(
                [
                    "APP_ENV=staging",
                    "OPENAI_API_KEY=sk-demo-1234567890abcdef",
                    "GEMINI_API_KEY=AIza-demo-9876543210wxyz",
                    "DEFAULT_MODEL=gpt-4o-mini",
                    "REQUEST_TIMEOUT_S=45",
                ]
            ),
            encoding="utf-8",
        )
        settings = Settings.from_env(env_file=temp_env, override=True)
        print("\n1) Valid .env loaded (masked summary):")
        print(json.dumps(settings.safe_summary(), indent=2))
        assert settings.app_env == "staging"
        assert settings.request_timeout_s == 45
        assert settings.safe_summary()["openai_api_key"] == "sk-de***cdef"
        assert settings.safe_summary()["gemini_api_key"] == "AIza-***wxyz"

    # 2. Missing required key -> fail-fast EnvironmentError
    _clear_test_env()
    try:
        Settings.from_env()
        raise AssertionError("Expected EnvironmentError for missing keys")
    except EnvironmentError as exc:
        print(f"\n2) Missing key caught (fail-fast): {exc}")

    # 3. Placeholder key -> rejected
    _clear_test_env()
    repo_root = Path(__file__).resolve().parents[2]
    example_env = Path(__file__).resolve().parent / "env.example"
    try:
        Settings.from_env(env_file=example_env, override=True)
        raise AssertionError("Expected EnvironmentError for placeholder keys")
    except EnvironmentError as exc:
        print(f"\n3) Placeholder key rejected: {exc}")

    # 4. Secret masking edge cases
    assert mask_secret("short") == "*****"
    assert mask_secret("") == "<empty>"
    print("\n4) Secret masking edge cases: PASSED")

    # 5. .gitignore guard check
    gitignore_path = repo_root / ".gitignore"
    gitignore_lines = [
        line.strip()
        for line in gitignore_path.read_text(encoding="utf-8").splitlines()
    ]
    assert ".env" in gitignore_lines and ".env.*" in gitignore_lines
    print("5) .gitignore protects .env and .env.*: PASSED")

    print("\n[PASS] All Day 29 environment & API key management checks passed!")


if __name__ == "__main__":
    main()

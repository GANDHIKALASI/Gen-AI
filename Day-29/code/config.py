"""
Day 29: Environment Variables & API Key Management
Centralized config loader with:
- python-dotenv support + pure-stdlib .env parser fallback
- Fail-fast startup validation for missing or placeholder API keys
- Secret masking helper for safe logging
"""

from dataclasses import dataclass
import os
from pathlib import Path
from typing import Dict, Optional

PLACEHOLDER_PREFIXES = ("your-", "replace-", "changeme", "xxx")


def load_env_file(env_path: Path, override: bool = False) -> Dict[str, str]:
    """Load key=value pairs from a .env file using dotenv if available, else stdlib."""
    try:
        from dotenv import dotenv_values  # type: ignore

        parsed = {k: v for k, v in dotenv_values(env_path).items() if v is not None}
    except ImportError:
        parsed = {}
        if env_path.exists():
            for raw_line in env_path.read_text(encoding="utf-8").splitlines():
                line = raw_line.strip()
                if not line or line.startswith("#") or "=" not in line:
                    continue
                key, value = line.split("=", 1)
                key = key.strip()
                value = value.strip().strip('"').strip("'")
                parsed[key] = value

    for k, v in parsed.items():
        if override or k not in os.environ:
            os.environ[k] = v
    return parsed


def mask_secret(secret: str, visible_prefix: int = 5, visible_suffix: int = 4) -> str:
    """Return a masked representation of an API key for safe logging."""
    if not secret:
        return "<empty>"
    if len(secret) <= visible_prefix + visible_suffix:
        return "*" * len(secret)
    return f"{secret[:visible_prefix]}***{secret[-visible_suffix:]}"


def _require_valid_key(env_name: str) -> str:
    value = os.getenv(env_name, "").strip()
    if not value:
        raise EnvironmentError(f"Missing required environment variable: {env_name}")
    lowered = value.lower()
    if any(lowered.startswith(prefix) for prefix in PLACEHOLDER_PREFIXES):
        raise EnvironmentError(
            f"Environment variable {env_name} still uses a placeholder value."
        )
    return value


@dataclass(frozen=True)
class Settings:
    app_env: str
    openai_api_key: str
    gemini_api_key: str
    default_model: str
    request_timeout_s: int

    @classmethod
    def from_env(cls, env_file: Optional[Path] = None, override: bool = False) -> "Settings":
        if env_file is not None:
            load_env_file(env_file, override=override)

        app_env = os.getenv("APP_ENV", "development").strip()
        openai_key = _require_valid_key("OPENAI_API_KEY")
        gemini_key = _require_valid_key("GEMINI_API_KEY")
        default_model = os.getenv("DEFAULT_MODEL", "gpt-4o-mini").strip()
        timeout_raw = os.getenv("REQUEST_TIMEOUT_S", "30").strip()

        try:
            timeout_s = int(timeout_raw)
        except ValueError as exc:
            raise EnvironmentError(
                f"REQUEST_TIMEOUT_S must be an integer, got: {timeout_raw!r}"
            ) from exc

        return cls(
            app_env=app_env,
            openai_api_key=openai_key,
            gemini_api_key=gemini_key,
            default_model=default_model,
            request_timeout_s=timeout_s,
        )

    def safe_summary(self) -> dict:
        """Return config summary with all API keys masked."""
        return {
            "app_env": self.app_env,
            "openai_api_key": mask_secret(self.openai_api_key),
            "gemini_api_key": mask_secret(self.gemini_api_key),
            "default_model": self.default_model,
            "request_timeout_s": self.request_timeout_s,
        }

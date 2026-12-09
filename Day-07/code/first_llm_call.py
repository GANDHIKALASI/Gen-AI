"""Day 07: First LLM API call script (Gemini SDK + safe dry-run mode)."""

from __future__ import annotations

import argparse
import os
from pathlib import Path


def load_local_env(env_path: Path) -> None:
    """Load key=value pairs from a local .env file into os.environ if unset."""
    if not env_path.exists():
        return
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


def call_gemini(prompt: str, model: str, dry_run: bool) -> str:
    """Call Gemini via google-genai SDK, or return a simulated trace in dry-run mode."""
    api_key = os.environ.get("GEMINI_API_KEY", "")
    if dry_run or not api_key:
        reason = "dry-run flag enabled" if dry_run else "GEMINI_API_KEY not set"
        return (
            f"[DRY-RUN ({reason})]\n"
            f"Model   : {model}\n"
            f"Prompt  : {prompt}\n"
            "Response: Generative AI creates new text, code, images, or audio "
            "by learning patterns from massive datasets."
        )

    from google import genai  # type: ignore[import-not-found]

    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(model=model, contents=prompt)
    return response.text or ""


def main() -> None:
    """Parse CLI args, load local .env safely, and print the LLM output."""
    parser = argparse.ArgumentParser(description="Day 07: First LLM API Call")
    parser.add_argument(
        "--prompt",
        default="Explain Generative AI in one crisp sentence.",
        help="Prompt to send to the LLM",
    )
    parser.add_argument(
        "--model",
        default="gemini-2.5-flash",
        help="Target Gemini model ID",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Simulate the API call without sending a network request",
    )
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parents[2]
    load_local_env(repo_root / ".env")

    output = call_gemini(prompt=args.prompt, model=args.model, dry_run=args.dry_run)
    print("=== Day 07: First LLM API Call ===")
    print(output)


if __name__ == "__main__":
    main()

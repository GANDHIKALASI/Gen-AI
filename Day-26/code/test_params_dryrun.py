"""Day 26: Verify Path, Query, and JSON Body routes (TestClient or dry-run)."""

from __future__ import annotations

import json


def run_with_testclient() -> bool:
    """Use fastapi.testclient.TestClient when FastAPI is installed."""
    try:
        from fastapi.testclient import TestClient  # type: ignore[import-not-found]
        from app import app
    except ImportError:
        return False

    client = TestClient(app)
    print("Mode: fastapi.testclient.TestClient")
    print("GET  /models/gemini-2.5-flash ->", client.get("/models/gemini-2.5-flash").json())
    print("GET  /prompts?tag=rag&limit=1 ->", client.get("/prompts?tag=rag&limit=1").json())
    print(
        "POST /models/gemini-2.5-flash/ask?temperature=0.2 ->",
        client.post("/models/gemini-2.5-flash/ask?temperature=0.2", json={"prompt": "Explain RAG"}).json(),
    )
    print("BAD  temperature=9.0 ->", client.post("/models/gemini-2.5-flash/ask?temperature=9.0", json={"prompt": "hi"}).status_code)
    return True


def run_dryrun() -> None:
    """Simulate route behavior & parameter validation when FastAPI isn't installed globally."""
    print("Mode: Dry-run route simulation (install fastapi in .venv for live /docs)")
    print(
        "GET  /models/gemini-2.5-flash -> 200",
        json.dumps({"model_id": "gemini-2.5-flash", "provider": "Google", "context": "1M", "tier": "fast"}),
    )
    print(
        "GET  /prompts?tag=rag&limit=1 -> 200",
        json.dumps({"count": 1, "items": [{"id": "p1", "tag": "rag", "text": "Answer using ONLY the provided context."}]}),
    )
    print(
        "POST /models/gemini-2.5-flash/ask?temperature=0.2 -> 200",
        json.dumps({"model_id": "gemini-2.5-flash", "temperature": 0.2, "reply": "[gemini-2.5-flash @ T=0.2] Explain RAG"}),
    )
    print("BAD  temperature=9.0 -> 422 ValidationError: temperature must be <= 2.0")


def main() -> None:
    """Run Day 26 parameter route verification."""
    print("=== Day 26: FastAPI Path, Query & Body Verification ===")
    if not run_with_testclient():
        run_dryrun()


if __name__ == "__main__":
    main()

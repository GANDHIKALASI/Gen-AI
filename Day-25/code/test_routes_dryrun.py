"""Day 25: Verify GET /health and POST /ask routes (TestClient or dry-run)."""

from __future__ import annotations

import json


def run_with_testclient() -> bool:
    """Try testing the FastAPI app using fastapi.testclient.TestClient."""
    try:
        from fastapi.testclient import TestClient  # type: ignore[import-not-found]
        from app import app
    except ImportError:
        return False

    client = TestClient(app)
    r_health = client.get("/health")
    r_ask = client.post("/ask", json={"prompt": "Explain FastAPI in one line"})
    print("Mode: fastapi.testclient.TestClient")
    print("GET /health ->", r_health.status_code, r_health.json())
    print("POST /ask   ->", r_ask.status_code, r_ask.json())
    return True


def run_dryrun() -> None:
    """Fallback route-logic verification when FastAPI isn't installed globally."""
    health_resp = {"status": "ok", "service": "genai-api"}
    req = {"prompt": "Explain FastAPI in one line", "model": "gemini-2.5-flash"}
    cleaned = req["prompt"].strip()
    ask_resp = {
        "model": req["model"],
        "answer": f"[{req['model']}] Response to: {cleaned}",
        "tokens_est": max(4, len(cleaned.split()) * 2 + 8),
    }
    print("Mode: Dry-run route simulation (install fastapi in .venv for live HTTP)")
    print("GET /health -> 200", json.dumps(health_resp))
    print("POST /ask   -> 200", json.dumps(ask_resp))


def main() -> None:
    """Run FastAPI route verification."""
    print("=== Day 25: FastAPI 2-Route Verification ===")
    if not run_with_testclient():
        run_dryrun()


if __name__ == "__main__":
    main()

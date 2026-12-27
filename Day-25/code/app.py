"""Day 25: 2-route FastAPI app (GET /health, POST /ask).

Run locally (inside .venv with fastapi + uvicorn installed):
    uvicorn app:app --reload
"""

from __future__ import annotations

from fastapi import FastAPI  # type: ignore[import-not-found]
from pydantic import BaseModel  # type: ignore[import-not-found]

app = FastAPI(title="GenAI 180-Day API", version="0.1.0")


class AskRequest(BaseModel):
    """Input payload for POST /ask."""

    prompt: str
    model: str = "gemini-2.5-flash"


class AskResponse(BaseModel):
    """Structured response returned by POST /ask."""

    model: str
    answer: str
    tokens_est: int


@app.get("/health")
def health() -> dict[str, str]:
    """Liveness check endpoint."""
    return {"status": "ok", "service": "genai-api"}


@app.post("/ask", response_model=AskResponse)
def ask(payload: AskRequest) -> AskResponse:
    """Process a user prompt and return a structured response."""
    cleaned = payload.prompt.strip()
    answer = f"[{payload.model}] Response to: {cleaned}"
    tokens_est = max(4, len(cleaned.split()) * 2 + 8)
    return AskResponse(model=payload.model, answer=answer, tokens_est=tokens_est)

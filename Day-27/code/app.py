"""Day 27: FastAPI app enforcing strict Pydantic request & response schemas.

Run locally:
    uvicorn app:app --reload
"""

from __future__ import annotations

from fastapi import FastAPI  # type: ignore[import-not-found]
from schemas import ChatRequest, ChatResponse

app = FastAPI(title="GenAI Pydantic API", version="0.3.0")


@app.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest) -> dict[str, object]:
    """Validate input with ChatRequest and filter output via response_model."""
    tokens_used = max(6, len(req.prompt.split()) * 2 + 10)
    return {
        "model": req.model,
        "answer": f"[{req.model} @ T={req.temperature}] {req.prompt}",
        "tokens_used": tokens_used,
        # Internal fields below are automatically stripped by response_model=ChatResponse:
        "internal_trace_id": "trace_secret_987",
        "raw_cost_usd": 0.00004,
    }

"""Day 26: FastAPI app demonstrating Path, Query, and Request Body parameters.

Run locally:
    uvicorn app:app --reload
Test in browser:
    http://127.0.0.1:8000/docs
"""

from __future__ import annotations

from fastapi import FastAPI, HTTPException, Path, Query  # type: ignore[import-not-found]
from pydantic import BaseModel  # type: ignore[import-not-found]

app = FastAPI(title="GenAI Params API", version="0.2.0")

MODELS: dict[str, dict[str, object]] = {
    "gemini-2.5-flash": {"provider": "Google", "context": "1M", "tier": "fast"},
    "claude-sonnet": {"provider": "Anthropic", "context": "200K", "tier": "balanced"},
    "gpt-4o-mini": {"provider": "OpenAI", "context": "128K", "tier": "fast"},
}

PROMPTS: list[dict[str, str]] = [
    {"id": "p1", "tag": "rag", "text": "Answer using ONLY the provided context."},
    {"id": "p2", "tag": "json", "text": "Return valid JSON with keys summary and priority."},
    {"id": "p3", "tag": "rag", "text": "Cite document IDs at the end of each claim."},
]


class PromptBody(BaseModel):
    """JSON body for POST /models/{model_id}/ask."""

    prompt: str


@app.get("/models/{model_id}")
def get_model(
    model_id: str = Path(..., min_length=2, description="Model identifier"),
) -> dict[str, object]:
    """Fetch metadata for a specific model using a Path parameter."""
    if model_id not in MODELS:
        raise HTTPException(status_code=404, detail=f"Model {model_id!r} not found")
    return {"model_id": model_id, **MODELS[model_id]}


@app.get("/prompts")
def list_prompts(
    tag: str | None = Query(None, description="Optional tag filter (e.g. rag, json)"),
    limit: int = Query(5, ge=1, le=50, description="Max results to return"),
) -> dict[str, object]:
    """Filter saved prompt templates using optional Query parameters."""
    filtered = [p for p in PROMPTS if tag is None or p["tag"] == tag]
    return {"count": len(filtered[:limit]), "items": filtered[:limit]}


@app.post("/models/{model_id}/ask")
def ask_model(
    body: PromptBody,
    model_id: str = Path(..., min_length=2),
    temperature: float = Query(0.2, ge=0.0, le=2.0),
) -> dict[str, object]:
    """Combine Path + Query + JSON Body in a single GenAI endpoint."""
    if model_id not in MODELS:
        raise HTTPException(status_code=404, detail=f"Model {model_id!r} not found")
    return {
        "model_id": model_id,
        "temperature": temperature,
        "reply": f"[{model_id} @ T={temperature}] {body.prompt.strip()}",
    }

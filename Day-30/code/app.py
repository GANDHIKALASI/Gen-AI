"""
Day 30: FastAPI Error Handling & HTTP Status Codes
Demonstrates status.HTTP_* constants, custom domain exceptions,
and global @app.exception_handler JSON envelopes.
"""

from typing import Optional

from fastapi import FastAPI, Header, Request, status
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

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
TEMPLATES_DB: dict[str, str] = {}

app = FastAPI(
    title="Day 30 Error Handling & HTTP Status Codes API",
    version="1.0.0",
)


class GenerateRequest(BaseModel):
    prompt: str = Field(..., max_length=2000)
    model: str = Field(default="gpt-4o-mini")
    simulate: Optional[str] = Field(default=None)


class TemplateRequest(BaseModel):
    name: str = Field(..., min_length=1, max_length=64)
    template: str = Field(..., min_length=1, max_length=2000)


@app.exception_handler(GenAIAPIError)
async def genai_exception_handler(request: Request, exc: GenAIAPIError) -> JSONResponse:
    return JSONResponse(
        status_code=exc.status_code,
        headers=exc.headers,
        content=exc.to_dict(),
    )


@app.post("/generate", status_code=status.HTTP_200_OK)
async def generate(
    payload: GenerateRequest,
    x_api_key: Optional[str] = Header(default=None),
) -> dict:
    if x_api_key != VALID_CLIENT_KEY:
        raise UnauthorizedClientError()
    if not payload.prompt.strip():
        raise InvalidPromptError()
    if payload.model not in SUPPORTED_MODELS:
        raise ModelNotFoundError(payload.model)
    if payload.simulate == "rate_limit":
        raise RateLimitExceededError(retry_after_s=15)
    if payload.simulate == "upstream_error":
        raise UpstreamLLMError(provider="openai")
    if payload.simulate == "timeout":
        raise LLMTimeoutError(timeout_s=30)

    return {
        "status": "ok",
        "model": payload.model,
        "reply": f"[{payload.model}] Response to: {payload.prompt.strip()}",
    }


@app.post("/templates", status_code=status.HTTP_201_CREATED)
async def create_template(
    payload: TemplateRequest,
    x_api_key: Optional[str] = Header(default=None),
) -> dict:
    if x_api_key != VALID_CLIENT_KEY:
        raise UnauthorizedClientError()
    TEMPLATES_DB[payload.name] = payload.template
    return {"status": "created", "name": payload.name, "status_code": 201}

"""
Day 28: Async Endpoints in FastAPI
Demonstrates async def endpoints, non-blocking I/O, and concurrent execution
using await asyncio.gather() for parallel LLM/tool calls.
"""

import asyncio
import time
from typing import List

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(
    title="Day 28 Async GenAI API",
    description="Async FastAPI endpoints with concurrent asyncio.gather() execution",
    version="1.0.0",
)


class AskRequest(BaseModel):
    prompt: str = Field(..., min_length=1, max_length=2000)
    model: str = Field(default="gpt-4o-mini")
    latency_sim: float = Field(default=0.25, ge=0.01, le=2.0)


class BatchAskRequest(BaseModel):
    prompts: List[str] = Field(..., min_length=1, max_length=10)
    model: str = Field(default="gpt-4o-mini")
    latency_sim: float = Field(default=0.25, ge=0.01, le=2.0)


async def simulated_llm_call(prompt: str, model: str, delay: float = 0.25) -> dict:
    """Non-blocking simulated LLM network call."""
    start = time.perf_counter()
    await asyncio.sleep(delay)
    elapsed = round(time.perf_counter() - start, 4)
    return {
        "model": model,
        "prompt": prompt,
        "reply": f"[{model}] Async response for: {prompt}",
        "latency_s": elapsed,
    }


def blocking_llm_call(prompt: str, model: str, delay: float = 0.25) -> dict:
    """Blocking simulated call (only safe inside def routes or asyncio.to_thread)."""
    start = time.perf_counter()
    time.sleep(delay)
    elapsed = round(time.perf_counter() - start, 4)
    return {
        "model": model,
        "prompt": prompt,
        "reply": f"[{model}] Sync response for: {prompt}",
        "latency_s": elapsed,
    }


@app.get("/health")
async def health_check() -> dict:
    return {"status": "ok", "mode": "async", "day": 28}


@app.post("/ask-async")
async def ask_async(payload: AskRequest) -> dict:
    result = await simulated_llm_call(
        prompt=payload.prompt,
        model=payload.model,
        delay=payload.latency_sim,
    )
    return {"execution": "single-async", "result": result}


@app.post("/batch-ask")
async def batch_ask(payload: BatchAskRequest) -> dict:
    """Runs all prompt calls concurrently on the event loop via asyncio.gather()."""
    start = time.perf_counter()
    tasks = [
        simulated_llm_call(prompt=p, model=payload.model, delay=payload.latency_sim)
        for p in payload.prompts
    ]
    results = await asyncio.gather(*tasks)
    total_elapsed = round(time.perf_counter() - start, 4)
    return {
        "execution": "concurrent-asyncio-gather",
        "count": len(results),
        "total_latency_s": total_elapsed,
        "results": results,
    }


@app.get("/sync-vs-async")
async def sync_vs_async_benchmark(count: int = 4, delay: float = 0.25) -> dict:
    """Compares sequential await vs. concurrent asyncio.gather() for N calls."""
    prompts = [f"Prompt #{i + 1}" for i in range(count)]

    seq_start = time.perf_counter()
    for p in prompts:
        await simulated_llm_call(prompt=p, model="gpt-4o-mini", delay=delay)
    seq_elapsed = round(time.perf_counter() - seq_start, 4)

    conc_start = time.perf_counter()
    await asyncio.gather(
        *[simulated_llm_call(prompt=p, model="gpt-4o-mini", delay=delay) for p in prompts]
    )
    conc_elapsed = round(time.perf_counter() - conc_start, 4)

    speedup = round(seq_elapsed / max(conc_elapsed, 1e-6), 2)
    return {
        "calls": count,
        "per_call_delay_s": delay,
        "sequential_s": seq_elapsed,
        "concurrent_s": conc_elapsed,
        "speedup_x": speedup,
    }

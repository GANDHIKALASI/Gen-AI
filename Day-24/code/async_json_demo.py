"""Day 24: Parse & write JSON with type hints + run async tasks via asyncio.gather."""

from __future__ import annotations

import asyncio
import json
import time
from pathlib import Path
from typing import TypedDict


class PromptTask(TypedDict):
    """Typed structure for a single prompt task loaded from JSON."""

    id: str
    prompt: str


class TaskResult(TypedDict):
    """Typed structure for an async task result."""

    id: str
    model: str
    status: str
    output: str


async def call_llm_async(task: PromptTask, model: str, delay_sec: float = 0.20) -> TaskResult:
    """Simulate a non-blocking async LLM API call."""
    await asyncio.sleep(delay_sec)
    return {
        "id": task["id"],
        "model": model,
        "status": "ok",
        "output": f"Processed ({task['id']}): {task['prompt'][:42]}...",
    }


async def run_sequential(tasks: list[PromptTask], model: str) -> tuple[list[TaskResult], float]:
    """Run async tasks one-by-one (sequentially) and measure elapsed time."""
    start = time.perf_counter()
    results: list[TaskResult] = []
    for task in tasks:
        results.append(await call_llm_async(task, model))
    return results, time.perf_counter() - start


async def run_concurrent(tasks: list[PromptTask], model: str) -> tuple[list[TaskResult], float]:
    """Run all async tasks concurrently with asyncio.gather()."""
    start = time.perf_counter()
    results = list(await asyncio.gather(*(call_llm_async(t, model) for t in tasks)))
    return results, time.perf_counter() - start


async def async_main() -> None:
    """Load JSON config, benchmark sequential vs. gather, and write JSON output."""
    day_dir = Path(__file__).resolve().parents[1]
    config_path = day_dir / "code" / "prompts_config.json"
    out_json_path = day_dir / "output" / "async_results.json"

    with config_path.open("r", encoding="utf-8") as f:
        config: dict[str, object] = json.load(f)

    model = str(config["model"])
    tasks: list[PromptTask] = config["tasks"]  # type: ignore[assignment]

    _, seq_sec = await run_sequential(tasks, model)
    conc_results, conc_sec = await run_concurrent(tasks, model)

    payload = {
        "model": model,
        "task_count": len(conc_results),
        "sequential_seconds": round(seq_sec, 3),
        "concurrent_seconds": round(conc_sec, 3),
        "speedup": round(seq_sec / conc_sec, 2) if conc_sec > 0 else 0.0,
        "results": conc_results,
    }

    with out_json_path.open("w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)

    print("=== Day 24: JSON + Type Hints + asyncio.gather() ===")
    print(f"Loaded tasks       : {len(tasks)} from {config_path.name}")
    print(f"Sequential runtime : {payload['sequential_seconds']:.3f}s")
    print(f"Concurrent runtime : {payload['concurrent_seconds']:.3f}s ({payload['speedup']}x faster)")
    print(f"Saved JSON output  : {out_json_path.name}")


if __name__ == "__main__":
    asyncio.run(async_main())

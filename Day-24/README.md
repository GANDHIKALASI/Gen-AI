# Day 24 — Working with JSON, Python Type Hints & Async/Await

| Field | Details |
| :--- | :--- |
| **Date** | Saturday, 26 Dec 2026 |
| **Topic** | Working with JSON + Python type hints + Introduction to async/await |
| **Section** | 4. Python, FastAPI & Streamlit |
| **Status** | ✅ Done |
| **Daily Rule** | 90 mins (`30m` Learn + `45m` Build + `15m` Notes) |

---

## 📖 What I Studied

- **Working with JSON (`json` module):** Reading/parsing JSON (`json.load`, `json.loads`) and serializing Python objects back to formatted JSON files (`json.dump`, `json.dumps(indent=2)`).
- **Python Type Hints:** Annotating parameters, return types, `list[str]`, `dict[str, Any]`, `Optional` (`str | None`), and `TypedDict` — essential for IDE autocomplete, static checking, and FastAPI/Pydantic.
- **Introduction to `async / await`:** Non-blocking I/O in Python using `async def`, `await`, and `asyncio.gather()` so multiple slow LLM API / DB calls run concurrently instead of waiting one-by-one.

---

## 🛠️ What I Built — JSON I/O + `asyncio.gather()` Concurrency

### 1. JSON Config → Async LLM Tasks → JSON Output
1. Loaded `code/prompts_config.json` with `json.load()` into typed `PromptTask` dicts.
2. Executed 3 async tasks (`summarize_doc`, `extract_entities`, `classify_tone`) concurrently with `asyncio.gather()`.
3. Wrote structured results + timing metrics to `output/async_results.json` using `json.dump(..., indent=2)`.

### 2. Sequential Sync vs. Concurrent `asyncio.gather` (`async_json_demo.py`)

| Execution Mode | 3 Simulated LLM Calls (`0.20s` each) | Total Elapsed Time | Speedup |
| :--- | :--- | :---: | :---: |
| **Sequential (One-by-One)** | `0.20s + 0.20s + 0.20s` | `~0.60s` | `1.0x` |
| **Concurrent (`asyncio.gather`)** | All 3 awaited together on event loop | `~0.20s` | **`~3.0x faster`** |

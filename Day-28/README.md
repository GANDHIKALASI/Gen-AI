# 📅 Day 28 — Async endpoints in FastAPI

| Field | Details |
| :--- | :--- |
| **Date** | Wednesday, 30 Dec 2026 |
| **Topic** | Async endpoints in FastAPI |
| **Section** | 4. Python, FastAPI & Streamlit |
| **Status** | ✅ Done |
| **Daily Rule** | 30m Learn + 45m Build + 15m Notes |

---

## 📖 What I Studied

- **Sync (`def`) vs. Async (`async def`) in FastAPI:**
  - `def` route handlers are dispatched by FastAPI/Starlette to an **AnyIO worker threadpool** so blocking calls don't freeze the main event loop.
  - `async def` route handlers run **directly on Uvicorn's `asyncio` event loop**, avoiding thread context-switching overhead and scaling cleanly for high-concurrency I/O (LLM APIs, vector DBs, HTTP tools).
- **Concurrent I/O with `await asyncio.gather()`:**
  - Awaiting coroutines one after another (`await call_a(); await call_b()`) is still sequential.
  - Wrapping independent `await`ables in `asyncio.gather(call_a(), call_b(), call_c())` runs them concurrently so total latency is roughly `max(durations)` instead of `sum(durations)`.
- **Avoiding Event-Loop Blocking Inside `async def`:**
  - Never use blocking calls like `time.sleep()`, `requests.get()`, or sync DB drivers inside `async def`—they freeze the entire event loop for all concurrent users.
  - Always use async-native libraries (`asyncio.sleep()`, `httpx.AsyncClient`, `AsyncOpenAI`) or offload unavoidable sync work via `asyncio.to_thread()`.

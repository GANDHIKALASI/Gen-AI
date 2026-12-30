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

---

## 🛠️ What I Built

Built an async FastAPI GenAI service (`Day-28/code/app.py`) with non-blocking endpoints and parallel LLM/tool fan-out via `asyncio.gather()`, plus an automated concurrency benchmark & dry-run suite (`Day-28/code/test_async_api.py`).

### Async Endpoints Implemented

| Method | Endpoint | Execution Pattern | Purpose |
| :--- | :--- | :--- | :--- |
| `GET` | `/health` | `async def` | Non-blocking service health check |
| `POST` | `/ask-async` | `async def` + `await` | Single async LLM generation call |
| `POST` | `/batch-ask` | `async def` + `asyncio.gather()` | Runs multiple prompts concurrently on the event loop |
| `GET` | `/sync-vs-async` | `def` vs `async def` | Compares sequential vs. parallel I/O latency |

### Concurrency Benchmark (Simulated 0.25s LLM I/O × 4 Prompts)

| Execution Mode | Total Latency | Speedup | Event Loop Behavior |
| :--- | :---: | :---: | :--- |
| **Sequential (`await` in loop)** | `~1.00s` | `1.0x` | Each prompt waits for the previous one to finish |
| **Concurrent (`asyncio.gather`)** | `~0.25s` | `~4.0x` | All 4 coroutines share the event loop concurrently |

---

## 💡 Key Points

- Use `async def` when calling `await`-compatible I/O clients (`httpx.AsyncClient`, `AsyncOpenAI`, async DB pools); use `def` only for legacy blocking libraries so FastAPI runs them in a worker threadpool.
- `asyncio.gather(*tasks)` is a huge win for GenAI apps: fan out RAG retrieval + guardrail checks + multi-model prompts simultaneously.
- Blocking the event loop inside `async def` (e.g., `time.sleep()` or `requests.get()`) stalls **all** in-flight requests on that Uvicorn worker.
- Always set `return_exceptions=False` (or handle exceptions explicitly) in `asyncio.gather()` so partial tool failures are caught cleanly.

---

## 📂 Code / Output

- **Notes:** [notes.md](./notes.md)
- **Async FastAPI App:** [code/app.py](./code/app.py)
- **Async Concurrency Test Script:** [code/test_async_api.py](./code/test_async_api.py)
- **Verified Output Log:** [output/async_api_output.txt](./output/async_api_output.txt)
- **Visual Diagram:** [output/day28_visual.png](./output/day28_visual.png)

---

## ❓ Doubts / Open Questions

- When deploying with Uvicorn/Gunicorn in production, how many worker processes should I pair with `async def` endpoints vs. `asyncio` concurrency limits (e.g., `asyncio.Semaphore` for rate-limited LLM APIs)?

---

## ➡️ Next Day

- **Day 29 (Thu, 31 Dec 2026):** Environment variables & API key management (`.env`, `python-dotenv`, `pydantic-settings`, and keeping secrets out of Git).

---

## 🇮🇳 Hinglish Explanation

Socho ek **chai-stall** par 3 customers aaye hain:
- **Sync (`def` sequential):** Ek customer ki chai banao, wait karo jab tak wo boil ho rahi hai, phir doosre ki shuru karo. 3 cups = `3 × time`.
- **Async (`async def` + `await asyncio.gather()`):** Teeno ke liye kettle ek saath chadha do! Jab tak pehli kettle boil ho rahi hai (`await`), doosri aur teesri bhi saath-saath ready ho rahi hain. Teeno cups lagbhag `1 × time` mein ready!

FastAPI mein jab hum LLM API, vector DB, aur web search ko `async def` endpoint ke andar `await asyncio.gather()` se chalate hain, toh server bina ruke hazaaron concurrent requests handle kar sakta hai. Bas ek rule yaad rakho: `async def` ke andar kabhi `time.sleep()` ya `requests.get()` mat chalao, warna poora event loop jam ho jaata hai!

---

## 📊 Visual Summary & Live Flow

![Day 28](https://img.shields.io/badge/Day-28-0ea5e9?style=for-the-badge)
![Topic](https://img.shields.io/badge/Topic-Async_FastAPI-10b981?style=for-the-badge)
![Concurrency](https://img.shields.io/badge/Concurrency-asyncio.gather-f59e0b?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Done-22c55e?style=for-the-badge)

![Day 28 Async FastAPI Visualization](./output/day28_visual.png)

```mermaid
flowchart LR
    C["Client POST /batch-ask"] --> E["FastAPI async def batch_ask()"]
    E --> G["await asyncio.gather(...)"]
    G --> L1["Coroutine 1: LLM Call"]
    G --> L2["Coroutine 2: Vector Search"]
    G --> L3["Coroutine 3: Guardrail Check"]
    L1 --> R["Merged JSON Response (~max latency)"]
    L2 --> R
    L3 --> R
```

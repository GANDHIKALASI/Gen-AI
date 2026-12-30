# 📝 Day 28 Notes — Async Endpoints in FastAPI

## 1. Execution Model: `def` vs `async def`

FastAPI (built on Starlette + AnyIO + Uvicorn) handles sync and async route functions differently:

| Route Signature | Where It Runs | Best Used For | Risk if Misused |
| :--- | :--- | :--- | :--- |
| `def route():` | **AnyIO Worker Threadpool** (default 40 threads) | Legacy blocking I/O (`requests`, `psycopg2`, `time.sleep`) | Threadpool exhaustion under very high concurrency |
| `async def route():` | **Main Uvicorn `asyncio` Event Loop** | Async I/O (`httpx.AsyncClient`, `AsyncOpenAI`, `asyncio.sleep`) | **Freezes all requests** if blocking code is called inside |

### Why Async Matters for GenAI APIs
- LLM inference calls are almost 100% **network I/O wait** (waiting 0.5s–10s for tokens over HTTP/SSE).
- With `async def`, a single Uvicorn worker can keep hundreds of open LLM/RAG connections in flight concurrently without spawning hundreds of OS threads.

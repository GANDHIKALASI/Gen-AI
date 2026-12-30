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

---

## 2. Common Async Pitfalls & `asyncio.gather()` Patterns

### ❌ Pitfall 1: Blocking Calls Inside `async def`
```python
# BAD: freezes the entire event loop!
@app.get("/bad")
async def bad_endpoint():
    time.sleep(2)
    return {"status": "blocked"}
```
**Fix:** Use `await asyncio.sleep(2)` or `await asyncio.to_thread(blocking_fn)` if a sync library is unavoidable.

### ❌ Pitfall 2: Sequential `await` When Tasks Are Independent
```python
# SLOW: 0.4s + 0.4s = 0.8s
a = await call_llm(prompt_1)
b = await call_llm(prompt_2)

# FAST: ~0.4s total via asyncio.gather()
a, b = await asyncio.gather(call_llm(prompt_1), call_llm(prompt_2))
```

### Quick Replacement Cheatsheet

| Blocking (Sync) | Non-Blocking (Async) |
| :--- | :--- |
| `time.sleep(1)` | `await asyncio.sleep(1)` |
| `requests.post(...)` | `async with httpx.AsyncClient() as c: await c.post(...)` |
| `OpenAI().chat.completions.create(...)` | `await AsyncOpenAI().chat.completions.create(...)` |
| CPU-bound / sync helper | `await asyncio.to_thread(sync_fn, arg)` |

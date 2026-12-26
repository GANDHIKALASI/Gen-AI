# Day 24 Notes — JSON, Python Type Hints & Async/Await

## 1. JSON Cheatsheet (`import json`)

- **`json.loads(s)`** → JSON string → Python `dict`/`list`
- **`json.dumps(obj, indent=2)`** → Python `dict`/`list` → pretty JSON string
- **`json.load(file)`** → Read JSON directly from an open file
- **`json.dump(obj, file, indent=2)`** → Write JSON directly to a file

---

## 2. Python Type Hints for GenAI & FastAPI

```python
from typing import TypedDict

class PromptTask(TypedDict):
    id: str
    model: str
    prompt: str

def summarize(items: list[str], max_items: int = 5) -> dict[str, int]:
    return {"count": min(len(items), max_items)}
```

- Python doesn't enforce type hints at runtime by default — **Pydantic & FastAPI** (coming Days 25–27) DO enforce them at runtime!

---

## 3. `async / await` & `asyncio.gather()`

- `async def foo():` defines a **coroutine** (doesn't run until awaited).
- `await foo()` pauses `foo` while waiting on I/O, letting the event loop run other tasks.
- `await asyncio.gather(t1(), t2(), t3())` launches multiple I/O tasks concurrently and returns all results in order.
- **Golden Rule:** Never call blocking `time.sleep()` or `requests.get()` inside `async def`; use `await asyncio.sleep()` or `httpx.AsyncClient`.

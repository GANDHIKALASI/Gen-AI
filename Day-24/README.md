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

---

## 🔑 Key Points

1. **`load/dump` vs `loads/dumps`:** `s` stands for **string** (`loads` = parse JSON string, `dumps` = convert to JSON string); without `s`, they read/write **files**.
2. **Type Hints Power FastAPI & Pydantic:** Annotating `def route(items: list[str]) -> dict[str, int]:` enables automatic request validation and OpenAPI docs in Day 25+.
3. **`async/await` Shines on I/O, Not CPU:** LLM API calls, vector DB queries, and HTTP fetches spend 99% of time waiting on the network — `asyncio.gather()` overlaps all that wait time!
4. **Never Block the Event Loop:** Inside an `async def` function, use `await asyncio.sleep(...)` or `httpx.AsyncClient` — never `time.sleep(...)` or `requests.get(...)`.

---

## 💻 Code / Output

- [code/prompts_config.json](./code/prompts_config.json) — Input JSON config defining typed prompt tasks.
- [code/async_json_demo.py](./code/async_json_demo.py) — Typed Python script reading JSON, running sequential vs. `asyncio.gather()` tasks, and writing `async_results.json`.
- [output/async_results.json](./output/async_results.json) — Generated structured JSON output with timing metrics.
- [output/async_demo_output.txt](./output/async_demo_output.txt) — Verified terminal output comparing sync vs. async runtime.
- [output/day24_visual.png](./output/day24_visual.png) — Visual timeline comparing sync vs. `asyncio.gather()`.
- See [notes.md](./notes.md) for JSON, type hints, and `asyncio` cheatsheet.

---

## ❓ Doubts

- None for Day 24.

---

## ➡️ Next Day

- **Day 25 (Sunday, 27 Dec 2026):** *Introduction to FastAPI + building REST APIs*.

---

## 🇮🇳 Hinglish Explanation (Easy Samajh)

- **JSON (`json.load` / `json.dumps`):** Har LLM API JSON bhejti aur leti hai. `loads/dumps` string ke liye aur `load/dump` file read/write karne ke liye use hota hai!
- **Type Hints kya hain?** Function ke inputs aur outputs ka data type likhna (`name: str`, `tokens: int`) — isse bugs pehle hi pakad mein aate hain aur kal **FastAPI** automatically isse API validation aur Swagger docs bana dega!
- **`async / await` aur `asyncio.gather` ka best example (Restaurant Waiter):**
  - **Sync:** Waiter Table 1 ka order kitchen mein dekar khada rehta hai jab tak khana na ban jaaye, phir Table 2 pe jaata hai (`0.2s + 0.2s + 0.2s = 0.6s`).
  - **Async (`asyncio.gather`):** Waiter 3 tables ke orders ek saath kitchen mein dekar wait karta hai — jab teeno ready hote hain toh ek saath **`~0.2s`** mein kaam khatam! Parallel LLM calls mein yeh **3x–10x speed** deta hai!

---

## 🖼️ Visual Badges, Image & Live Flow

![JSON](https://img.shields.io/badge/Data-JSON_%26_Type_Hints-F59E0B?style=for-the-badge)
![Asyncio](https://img.shields.io/badge/Concurrency-async_%2F_await-38BDF8?style=for-the-badge)

![Day 24 JSON Type Hints and Asyncio Visualization](./output/day24_visual.png)

```mermaid
flowchart LR
    CFG["📄 prompts_config.json"] --> LOAD["📖 json.load() + Type Hints"]
    LOAD --> G["⚡ asyncio.gather()"]
    G --> T1["🧠 Async Task 1 (0.2s)"]
    G --> T2["🧠 Async Task 2 (0.2s)"]
    G --> T3["🧠 Async Task 3 (0.2s)"]
    T1 --> OUT["💾 json.dump() -> async_results.json (~0.2s total)"]
    T2 --> OUT
    T3 --> OUT
```

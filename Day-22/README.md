# Day 22 — Python for GenAI: Virtual Environments & Core Refresher

| Field | Details |
| :--- | :--- |
| **Date** | Thursday, 24 Dec 2026 |
| **Topic** | Python for GenAI — env setup, virtual environments + Python refresher: variables, types, conditions, loops |
| **Section** | 4. Python, FastAPI & Streamlit |
| **Status** | ✅ Done |
| **Daily Rule** | 90 mins (`30m` Learn + `45m` Build + `15m` Notes) |

---

## 📖 What I Studied

- **Why Virtual Environments (`venv`):** Isolates project dependencies (`openai`, `fastapi`, `langchain`) so one project's package upgrade never breaks another project or the system Python.
- **`requirements.txt`:** A reproducible manifest of all Python packages needed for this GenAI course (`pip install -r requirements.txt`).
- **Python Refresher for GenAI:** Core data types (`str`, `int`, `float`, `bool`), conditional routing (`if / elif / else`), and `for` / `while` loops for batching prompts and retrying API calls.

---

## 🛠️ What I Built — `requirements.txt` & 5 Quick Python Exercises

### 1. Course `requirements.txt`
Created [code/requirements.txt](./code/requirements.txt) with the core GenAI stack:
`python-dotenv`, `openai`, `google-genai`, `anthropic`, `pydantic`, `fastapi`, `uvicorn`, `streamlit`.

### 2. Five GenAI-Flavored Python Exercises (`python_refresher.py`)

| # | Exercise | Python Concept Used | Result |
| :---: | :--- | :--- | :--- |
| **1** | **Token Budget Check** | Variables & types (`str`, `int`, `float`, `bool`) | Estimates cost & checks budget ✅ |
| **2** | **Model Tier Router** | `if / elif / else` conditions | Routes simple → `Flash`, medium → `Sonnet`, complex → `o3` ✅ |
| **3** | **Prompt Batch Processor** | `for` loop + string formatting | Formats 3 prompts cleanly ✅ |
| **4** | **API Retry Loop** | `while` loop + counter | Retries transient error and succeeds on attempt 3 ✅ |
| **5** | **Token Cost Accumulator** | Loop + arithmetic aggregation | Sums total input/output tokens & USD cost ✅ |

---

## 🔑 Key Points

1. **Always Use a Virtual Environment (`.venv`):** Never `pip install` GenAI SDKs globally — keep `.venv/` isolated and listed in `.gitignore`.
2. **Pin Dependencies in `requirements.txt`:** Lets anyone clone your repo and recreate your exact environment with `pip install -r requirements.txt`.
3. **Clean Python Types Prevent Bugs:** Knowing `int` vs `float` vs `str` vs `bool` matters when validating LLM JSON outputs and API payloads.
4. **Loops & Conditions Power Every AI App:** Routing models (`if/elif`), batching documents (`for`), and retrying rate-limited APIs (`while`) all rely on core Python control flow.

---

## 💻 Code / Output

- [code/requirements.txt](./code/requirements.txt) — GenAI course dependencies manifest.
- [code/python_refresher.py](./code/python_refresher.py) — Python script solving 5 GenAI-themed refresher exercises.
- [output/exercises_output.txt](./output/exercises_output.txt) — Verified output from running `python_refresher.py`.
- [output/day22_visual.png](./output/day22_visual.png) — Visual summary of `.venv`, `requirements.txt`, and Python building blocks.
- See [notes.md](./notes.md) for `venv` commands and Python refresher cheatsheet.

---

## ❓ Doubts

- None for Day 22.

---

## ➡️ Next Day

- **Day 23 (Friday, 25 Dec 2026):** *Functions, modules, packages + lists, dicts, tuples, sets + Object-oriented Python + exception handling* — Refactor a script into modules + Build a small class with error handling.

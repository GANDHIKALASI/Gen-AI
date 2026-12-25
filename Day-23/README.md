# Day 23 — Functions, Modules, Collections, OOP & Exception Handling

| Field | Details |
| :--- | :--- |
| **Date** | Friday, 25 Dec 2026 |
| **Topic** | Functions, modules, packages + lists, dicts, tuples, sets + Object-oriented Python + exception handling |
| **Section** | 4. Python, FastAPI & Streamlit |
| **Status** | ✅ Done |
| **Daily Rule** | 90 mins (`30m` Learn + `45m` Build + `15m` Notes) |

---

## 📖 What I Studied

- **Functions, Modules & Packages:** Splitting single-file scripts into reusable functions, `.py` modules, and `__init__.py` packages (`from genai_pkg import LLMClient`).
- **Python Collections in GenAI:** Using `list` (ordered messages), `dict` (JSON payloads & token stats), `tuple` (immutable coordinates/pricing), and `set` (fast membership & deduplication).
- **Object-Oriented Python (OOP):** Bundling state (model name, token budget, conversation history) and behavior (`ask()`, `summary()`) inside clean classes.
- **Exception Handling (`try / except / raise`):** Defining custom exceptions (`EmptyPromptError`, `BudgetExceededError`) so invalid inputs or budget overruns fail gracefully instead of crashing the app.

---

## 🛠️ What I Built — Modular `genai_pkg/` + `LLMClient` Class

### 1. Refactored Script into a Clean Package (`code/genai_pkg/`)
- `genai_pkg/__init__.py` — Exposes public classes (`LLMClient`, `EmptyPromptError`, `BudgetExceededError`, `UnsupportedModelError`).
- `genai_pkg/exceptions.py` — Domain-specific custom exceptions for clean error handling.
- `genai_pkg/client.py` — `LLMClient` class managing supported models, token budget, message history, and usage stats.
- `code/main.py` — Clean runner testing valid calls + caught exceptions.

### 2. How All 4 Collections Were Used in `LLMClient`

| Collection | Mutable? | Ordered / Unique | How Used in `LLMClient` |
| :--- | :---: | :--- | :--- |
| **`list`** | Yes | Ordered, allows duplicates | Stores `history` of `{"role": ..., "content": ...}` turns |
| **`dict`** | Yes | Key → Value mapping | Tracks `usage` (`{"calls": ..., "tokens": ...}`) |
| **`tuple`** | No | Immutable ordered pair | Stores `(input_tokens, output_tokens)` per turn |
| **`set`** | Yes | Unordered, unique items | Fast `O(1)` validation against `SUPPORTED_MODELS` |

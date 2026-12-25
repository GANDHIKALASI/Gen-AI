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

---

## 🔑 Key Points

1. **Separate Concerns Early:** Putting custom exceptions, client state, and CLI/entry-point logic into separate modules keeps AI apps clean as they grow.
2. **Pick the Right Collection:** Use `set` for fast membership/dedup (`O(1)`), `tuple` for fixed read-only records, `dict` for JSON-like payloads, and `list` for ordered sequences.
3. **Fail Loudly with Custom Exceptions:** Raising `BudgetExceededError` or `EmptyPromptError` beats returning `None` or crashing with a generic `KeyError`.
4. **Always Catch Specific Exceptions:** Use `except (EmptyPromptError, BudgetExceededError) as exc:` instead of bare `except Exception:`.

---

## 💻 Code / Output

- [code/genai_pkg/__init__.py](./code/genai_pkg/__init__.py) — Package exports.
- [code/genai_pkg/exceptions.py](./code/genai_pkg/exceptions.py) — Custom exception hierarchy.
- [code/genai_pkg/client.py](./code/genai_pkg/client.py) — `LLMClient` OOP class with budget tracking and validation.
- [code/main.py](./code/main.py) — Entry-point script exercising valid calls and error handling.
- [output/oop_modules_output.txt](./output/oop_modules_output.txt) — Verified execution output.
- [output/day23_visual.png](./output/day23_visual.png) — Visual summary of modules, collections, and OOP error handling.
- See [notes.md](./notes.md) for collection trade-offs and OOP notes.

---

## ❓ Doubts

- None for Day 23.

---

## ➡️ Next Day

- **Day 24 (Saturday, 26 Dec 2026):** *Working with JSON + Python type hints + Introduction to async/await*.

---

## 🇮🇳 Hinglish Explanation (Easy Samajh)

- **Modules & Packages kya hain?** Ek badi `.py` file mein sab kuch ghusaane ke bajaye, code ko alag files mein baantna (`exceptions.py`, `client.py`, `main.py`) aur `__init__.py` se ek clean package (`genai_pkg`) banana!
- **4 Collections ka simple use:**
  - **`list`:** Chat messages ko order mein rakhne ke liye.
  - **`dict`:** JSON data (`{"role": "user", "content": "hi"}`) aur token stats rakhne ke liye.
  - **`tuple`:** Fixed data jo change na ho (`(input_tokens, output_tokens)`).
  - **`set`:** Unique allowed models (`{"gemini-2.5-flash", "gpt-4o-mini"}`) fast check karne ke liye.
- **OOP + Exception Handling:** `LLMClient` class apna state (budget, history) sambhalti hai, aur agar koi blank prompt bheje ya budget cross kare, toh `try/except` se cleanly error handle ho jaata hai bina app crash hue!

---

## 🖼️ Visual Badges, Image & Live Flow

![OOP](https://img.shields.io/badge/Python-OOP_%26_Modules-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Collections](https://img.shields.io/badge/Data-list_dict_tuple_set-F59E0B?style=for-the-badge)
![Exceptions](https://img.shields.io/badge/Safety-Custom_Exceptions-10B981?style=for-the-badge)

![Day 23 Python Modules Collections OOP Visualization](./output/day23_visual.png)

```mermaid
flowchart LR
    M["🚀 main.py"] --> PKG["📦 genai_pkg/"]
    PKG --> C["🧱 client.py (LLMClient)<br/>list + dict + tuple + set"]
    PKG --> EX["🛡️ exceptions.py<br/>EmptyPrompt / BudgetExceeded"]
    C -- "Validates & Tracks" --> OK["✅ Reply + Usage Stats"]
    C -- "Invalid Input / Over Budget" --> EX
    EX -- "Caught by try/except" --> SAFE["🙏 Graceful Error Message"]
```

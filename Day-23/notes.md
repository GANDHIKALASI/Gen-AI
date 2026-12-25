# Day 23 Notes — Modules, Collections, OOP & Exception Handling

## 1. Python Collections Cheatsheet

| Type | Syntax | Ordered | Mutable | Unique | GenAI Use Case |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `list` | `["a", "b"]` | Yes | Yes | No | Chat `messages` array, RAG retrieved chunks |
| `dict` | `{"k": "v"}` | Yes | Yes | Keys unique | API JSON payloads, token stats, metadata |
| `tuple` | `("a", 1)` | Yes | **No** | No | Fixed `(input_tok, output_tok)` or `(model, price)` pairs |
| `set` | `{"a", "b"}` | No | Yes | **Yes** | Deduplicating doc IDs, `O(1)` allowed model lookup |

---

## 2. Functions, Modules & Packages

- **Function:** Reusable unit of logic with type hints and a concise docstring.
- **Module:** Any `.py` file (e.g., `client.py`, `exceptions.py`).
- **Package:** A directory with `__init__.py` grouping related modules cleanly.

# Day 22 Notes — Python for GenAI: `venv` & Core Refresher

## 1. Virtual Environment (`venv`) Setup Cheatsheet

```bash
# 1. Create virtual environment
python3 -m venv .venv

# 2. Activate it (Linux / macOS)
source .venv/bin/activate

# 3. Install course dependencies
pip install -r Day-22/code/requirements.txt

# 4. Freeze exact versions (when needed)
pip freeze > requirements.txt

# 5. Deactivate when done
deactivate
```

- Always keep `.venv/` and `.env` inside `.gitignore`.

---

## 2. Python Basics Refresher (GenAI Context)

- **Variables & Types:**
  - `model_name: str = "gemini-2.5-flash"`
  - `max_tokens: int = 512`
  - `temperature: float = 0.2`
  - `stream: bool = True`
- **Conditionals (`if / elif / else`):** Route tasks by complexity/cost, handle `finish_reason == "length"`, or block flagged prompts.
- **Loops (`for` / `while`):**
  - `for` loop: Iterate over chunks in RAG, evaluate 20 test prompts, or sum token usage.
  - `while` loop: Retry transient API `429` / `503` errors up to `max_retries`.

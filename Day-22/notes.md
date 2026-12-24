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

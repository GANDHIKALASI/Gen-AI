# 📝 Day 31 Notes — Introduction to Streamlit & Core Components

## 1. Setup & Execution Model

### Project Setup Commands
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install streamlit
streamlit run Day-31/code/app.py
```

### How Streamlit Executes Your Script
- Unlike traditional event-driven UIs (where each button binds a separate callback), Streamlit uses a **reactive top-to-bottom script rerun**.
- Whenever any widget changes:
  1. Streamlit reruns `app.py` from line 1 to the end.
  2. Each widget returns its latest value from the browser.
  3. Only the changed DOM elements are patched cleanly in the browser.
- **Important:** `st.set_page_config(...)` must be the **first** Streamlit call in the script.

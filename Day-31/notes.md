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

---

## 2. Core Widgets Cheatsheet (Text, Buttons, Inputs, Select)

| Widget | Example Call | Return Type | GenAI Use Case |
| :--- | :--- | :--- | :--- |
| **`st.title`** | `st.title("Prompt Playground")` | `DeltaGenerator` | App heading |
| **`st.caption`** | `st.caption("Fast GenAI UI")` | `DeltaGenerator` | Subtitles & helper hints |
| **`st.text_input`** | `st.text_input("System Role", "Helpful tutor")` | `str` | Short single-line inputs / tags |
| **`st.text_area`** | `st.text_area("Prompt", height=140)` | `str` | Multi-line prompts & context |
| **`st.selectbox`** | `st.selectbox("Model", ["gpt-4o-mini", "gemini-2.5-flash"])` | `str` | Model / persona picker |
| **`st.slider`** | `st.slider("Temperature", 0.0, 1.0, 0.3)` | `float` / `int` | Sampling temperature / Top-P |
| **`st.number_input`** | `st.number_input("Max Tokens", 64, 2048, 512)` | `int` / `float` | Token budget |
| **`st.button`** | `st.button("Generate", type="primary")` | `bool` | Trigger LLM generation |

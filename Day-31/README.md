# 📅 Day 31 — Introduction to Streamlit + project setup; components (text, buttons, inputs, select)

| Field | Details |
| :--- | :--- |
| **Date** | Saturday, 02 Jan 2027 |
| **Topic** | Introduction to Streamlit + project setup; components (text, buttons, inputs, select) |
| **Section** | 4. Python, FastAPI & Streamlit |
| **Status** | ✅ Done |
| **Daily Rule** | 30m Learn + 45m Build + 15m Notes |

---

## 📖 What I Studied

- **What Is Streamlit?**
  - An open-source Python framework for turning Python scripts into interactive web apps without writing HTML, CSS, or JavaScript.
  - Ideal for GenAI prototypes, prompt playgrounds, RAG demos, and internal evaluation dashboards.
- **Project Setup & Running Locally:**
  - Install inside `.venv`: `pip install streamlit`.
  - Launch any script with: `streamlit run Day-31/code/app.py` (serves on `http://localhost:8501` with live hot-reload).
- **The Streamlit Rerun Execution Model:**
  - Every time a user types in an input, moves a slider, or clicks a button, Streamlit **reruns the entire Python script from top to bottom**.
  - Widget functions (`st.text_input`, `st.selectbox`, `st.slider`) return their current value directly; `st.button()` returns `True` only on the rerun triggered by clicking it.
- **Core Day 31 Components:**
  - **Text & Layout:** `st.set_page_config()`, `st.title()`, `st.caption()`, `st.subheader()`, `st.sidebar`.
  - **Inputs & Selection:** `st.text_input()`, `st.text_area()`, `st.selectbox()`, `st.slider()`, `st.number_input()`.
  - **Actions & Feedback:** `st.button()`, `st.warning()`, `st.success()`, `st.json()`.

---

## 🛠️ What I Built

Built a **GenAI Prompt Playground** in Streamlit (`Day-31/code/app.py`) with sidebar model configuration, system/user prompt inputs, a run button, validation warnings, and structured JSON output—plus an automated verification script (`Day-31/code/test_streamlit_app.py`).

### UI Components Used

| Component | Streamlit API | Role in App |
| :--- | :--- | :--- |
| **Page Setup** | `st.set_page_config(...)` | Sets browser title, icon, and centered layout |
| **Header Text** | `st.title()`, `st.caption()` | Displays playground title and subtitle |
| **Model Select** | `st.sidebar.selectbox()` | Picks between `gpt-4o-mini`, `gemini-2.5-flash`, `claude-3-5-haiku` |
| **Sampling Slider** | `st.sidebar.slider()` | Sets temperature (`0.0` to `1.0`) |
| **Max Tokens** | `st.sidebar.number_input()` | Caps output token budget (`64` to `2048`) |
| **System Role** | `st.text_input()` | Single-line assistant persona input |
| **User Prompt** | `st.text_area()` | Multi-line prompt editor |
| **Action Trigger** | `st.button("Generate Response")` | Validates prompt and renders response |

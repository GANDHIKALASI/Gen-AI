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

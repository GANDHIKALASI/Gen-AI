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

---

## 💡 Key Points

- `st.set_page_config()` **must** be the very first Streamlit command called in `app.py`.
- Keep pure-Python helper functions (like `build_prompt_response()`) separate from `st.*` calls so they are easy to unit-test and reuse with FastAPI or LangChain.
- `st.button()` is stateless across reruns (it returns `True` only on the click rerun); persistent chat history requires `st.session_state` (coming on Day 33).
- Always validate `prompt.strip()` after a button click and show `st.warning()` instead of firing empty LLM requests.

---

## 📂 Code / Output

- **Notes:** [notes.md](./notes.md)
- **Streamlit Playground App:** [code/app.py](./code/app.py)
- **Verification Script:** [code/test_streamlit_app.py](./code/test_streamlit_app.py)
- **Verified Output Log:** [output/streamlit_app_output.txt](./output/streamlit_app_output.txt)
- **Visual Diagram:** [output/day31_visual.png](./output/day31_visual.png)

---

## ❓ Doubts / Open Questions

- When connecting Streamlit to a FastAPI backend (`httpx.post(...)`), how do we stream tokens smoothly with `st.write_stream()` without blocking the UI?

---

## ➡️ Next Day

- **Day 32 (Sun, 03 Jan 2027):** Displaying text, images, tables & JSON in Streamlit (building a structured results page for an LLM call).

---

## 🇮🇳 Hinglish Explanation

Streamlit ko aise samjho jaise **React/HTML bina seekhe sirf Python mein UI banana**:
- Aap sirf `st.title()`, `st.text_area()`, `st.selectbox()`, aur `st.button()` likhte ho, aur Streamlit automatically ek clean web app bana deta hai.
- Sabse important baat: jab bhi user kisi slider, dropdown, ya button par click karta hai, Streamlit **poora Python script upar se neeche dobara run** karta hai!
- Isliye `st.button()` sirf click waale rerun par `True` hota hai — aur isi wajah se hum inputs validate karke turant `st.success()` aur `st.json()` dikha sakte hain.

---

## 📊 Visual Summary & Live Flow

![Day 31](https://img.shields.io/badge/Day-31-0ea5e9?style=for-the-badge)
![Topic](https://img.shields.io/badge/Topic-Streamlit_Intro-ff4b4b?style=for-the-badge)
![Widgets](https://img.shields.io/badge/Widgets-Inputs_Select_Button-10b981?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Done-22c55e?style=for-the-badge)

![Day 31 Streamlit Intro & Components](./output/day31_visual.png)

```mermaid
flowchart LR
    U["User Interacts with Widget"] --> R["Streamlit Reruns app.py Top-to-Bottom"]
    R --> S["Read Sidebar (selectbox, slider, number_input)"]
    S --> I["Read Inputs (text_input, text_area)"]
    I --> B{"st.button('Generate Response') Clicked?"}
    B -- No --> W["Wait for User Action"]
    B -- Yes --> V{"Prompt Non-Empty?"}
    V -- No --> Warn["st.warning('Enter a prompt')"]
    V -- Yes --> Out["Render st.success() + st.json()"]
```

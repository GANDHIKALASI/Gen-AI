# Day 19 — Prompt Templates, Dynamic Variables & Prompt Chaining

| Field | Details |
| :--- | :--- |
| **Date** | Monday, 21 Dec 2026 |
| **Topic** | Prompt templates, dynamic variables + prompt chaining |
| **Section** | 3. Prompt Engineering |
| **Status** | ✅ Done |
| **Daily Rule** | 90 mins (`30m` Learn + `45m` Build + `15m` Notes) |

---

## 📖 What I Studied

- **Prompt Templates & Dynamic Variables:** Instead of copy-pasting prompts everywhere, you define reusable templates with placeholders (`{customer_name}`, `{ticket_text}`, `{tone}`) and validate that all required variables are supplied before calling the LLM.
- **Prompt Chaining:** Breaking a complex multi-step task into **2+ smaller, focused LLM calls** where the validated output of Step 1 becomes a dynamic input variable for Step 2.
- **Why Chaining Matters:** Mega-prompts with 10 simultaneous instructions drop accuracy; chaining gives higher reliability, easier debugging, and per-step model routing.

---

## 🛠️ What I Built — Reusable Template + 2-Step Prompt Chain

### 1. Reusable `PromptTemplate` Class
- Automatically discovers `{variable}` placeholders and raises a clear `ValueError` if any required variable is missing.
- Keeps prompt text cleanly separated from Python application logic.

### 2. Two-Step Support Automation Chain (`prompt_chain_demo.py`)

| Chain Step | Template Used | Input Variables | Output Passed Forward |
| :---: | :--- | :--- | :--- |
| **Step 1: Extract** | `EXTRACT_TEMPLATE` | `{ticket_text}` | Validated JSON: `{"issue": ..., "severity": ..., "eta_hours": ...}` |
| **Step 2: Draft Reply** | `REPLY_TEMPLATE` | `{customer_name}`, `{issue}`, `{severity}`, `{eta_hours}` | Personalized, empathetic customer email |

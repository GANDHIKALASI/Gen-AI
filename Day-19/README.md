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

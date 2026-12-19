# Day 17 — Role/Persona Prompting, Message Roles & Context Grounding

| Field | Details |
| :--- | :--- |
| **Date** | Saturday, 19 Dec 2026 |
| **Topic** | Role / persona prompting + system vs user vs assistant messages + Instruction prompting + providing context & relevant information |
| **Section** | 3. Prompt Engineering |
| **Status** | ✅ Done |
| **Daily Rule** | 90 mins (`30m` Learn + `45m` Build + `15m` Notes) |

---

## 📖 What I Studied

- **Role / Persona Prompting:** Assigning a specific identity (e.g., *"Senior Cloud FinOps Engineer"*) focuses the model's vocabulary, depth, and decision-making style.
- **`system` vs. `user` vs. `assistant` Messages:**
  - `system`: Highest-priority instructions — sets persona, rules, constraints, and refusal boundaries.
  - `user`: The current request, input data, and retrieved context.
  - `assistant`: Past model responses (or hand-written few-shot examples) in conversation history.
- **Instruction Prompting & Context Grounding:** Giving the model clear step-by-step instructions plus the **relevant facts/logs** prevents guessing and cuts hallucinations dramatically.

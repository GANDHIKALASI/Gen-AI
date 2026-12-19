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

---

## 🛠️ What I Built — Persona Prompt & Context Grounding Measurement

### 1. Clear `system` Persona Prompt
> *"You are a Senior Cloud FinOps Engineer. Diagnose cost anomalies using ONLY the provided billing metrics. Return: (1) Root Cause, (2) Exact Dollar/GB Impact, (3) 1 Concrete Fix. If data is missing, state what is missing."*

### 2. Measuring Improvement: No Context vs. With Relevant Context
Task: **`"Why did our AWS bill jump 42% this week?"`**

| Metric | ❌ Without Context (Prompt Only) | ✅ With Persona + Context (`NAT +310 GB`, `S3 logs`) |
| :--- | :--- | :--- |
| **Root-Cause Precision** | Generic checklist (`EC2`, `RDS`, `S3` guesses) | Pinpoints `us-east-1 NAT Gateway (+310 GB)` immediately |
| **Groundedness** | 20% (speculative) | 95% (every claim backed by provided billing facts) |
| **Actionability** | Low (needs 3+ follow-ups) | High (`Add S3 Gateway VPC Endpoint` on first reply) |
| **Hallucination Risk** | High | Very Low (constrained by `system` rule) |

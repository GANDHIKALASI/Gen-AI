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

---

## 🔑 Key Points

1. **System Message = Policy Layer:** Put stable persona, tone, format rules, and safety guardrails in `system` — never mix them with untrusted user input.
2. **Relevant Context > Long Context:** Dump only the relevant facts/logs into `user` context; noisy irrelevant text hurts accuracy.
3. **Explicit Fallback Prevents Hallucination:** Adding *"If the answer is not in the context, say 'I don't know'"* stops confident guessing.
4. **Assistant Prefill Trick:** You can include synthetic `assistant` turns in `messages` to steer few-shot tone and format reliably.

---

## 💻 Code / Output

- [code/messages_context_demo.py](./code/messages_context_demo.py) — Python script constructing `system` / `user` / `assistant` message payloads and scoring No-Context vs. Context-Grounded responses.
- [output/persona_context_eval.txt](./output/persona_context_eval.txt) — Verified evaluation report from running `messages_context_demo.py`.
- [output/day17_visual.png](./output/day17_visual.png) — Visual diagram of message roles and context-grounding improvement.
- See [notes.md](./notes.md) for message hierarchy and context engineering best practices.

---

## ❓ Doubts

- None for Day 17.

---

## ➡️ Next Day

- **Day 18 (Sunday, 20 Dec 2026):** *Structured prompting: XML & JSON, output formatting & format constraints* — Force JSON output and validate it in code.

---

## 🇮🇳 Hinglish Explanation (Easy Samajh)

- **System, User, Assistant messages ka simple matlab:**
  - **System:** Model ka **role & rules** (*"Tum ek Senior Cloud Engineer ho, sirf diye gaye data se jawab do"*). Yeh boss ki instruction hai!
  - **User:** Tumhara **actual sawal + relevant data/context**.
  - **Assistant:** Model ka **pichla reply** (chat history ya example replies).
- **Context add karne se kya badalta hai?**
  - Bina context ke poochoge *"AWS bill kyun badha?"* → model 10 generic guesses dega (EC2, S3, RDS...).
  - Par jab tum **exact billing context** (`NAT Gateway +310 GB`) doge → model seedha exact root cause aur fix (`Add S3 VPC Endpoint`) dega — **no hallucination, 95%+ accuracy**!

---

## 🖼️ Visual Badges, Image & Live Flow

![PersonaPrompting](https://img.shields.io/badge/Technique-Role_%26_Persona-F59E0B?style=for-the-badge)
![MessageRoles](https://img.shields.io/badge/Messages-System_%7C_User_%7C_Assistant-38BDF8?style=for-the-badge)
![Context](https://img.shields.io/badge/Grounding-Context_First-10B981?style=for-the-badge)

![Day 17 Message Roles and Context Grounding Visualization](./output/day17_visual.png)

```mermaid
flowchart LR
    SYS["🛡️ System Message<br/>Persona + Rules + Fallback"] --> LLM["🧠 LLM"]
    CTX["📄 Relevant Context<br/>Logs / Metrics / Docs"] --> USR["👤 User Message<br/>Task + Context"]
    USR --> LLM
    HIS["💬 Assistant History<br/>Prior / Example Replies"] --> LLM
    LLM --> OUT["✅ Grounded, Persona-Aligned Answer"]
```

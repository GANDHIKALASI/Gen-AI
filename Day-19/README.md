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

---

## 🔑 Key Points

1. **Validate Template Variables Early:** Missing variables should fail fast in Python before wasting an API call.
2. **Validate Between Chain Steps:** Parse and validate Step 1's JSON output before feeding it into Step 2 — otherwise bad data cascades downstream.
3. **Chaining Enables Smart Routing:** Run Step 1 (extraction) on a fast/cheap model (`Flash` / `4o-mini`) and Step 2 (nuanced writing) on a stronger model if needed.
4. **Watch Latency Trade-Off:** Each extra chain step adds 1 network round-trip, so chain only when splitting genuinely improves accuracy or modularity.

---

## 💻 Code / Output

- [code/prompt_chain_demo.py](./code/prompt_chain_demo.py) — Python script implementing a reusable `PromptTemplate` class and executing the 2-step Extract → Draft Reply chain.
- [output/chain_output.txt](./output/chain_output.txt) — Verified execution trace showing rendered templates, Step 1 JSON, and Step 2 final email.
- [output/day19_visual.png](./output/day19_visual.png) — Visual diagram of reusable templates and the 2-step prompt chain.
- See [notes.md](./notes.md) for template safety and chaining patterns.

---

## ❓ Doubts

- None for Day 19.

---

## ➡️ Next Day

- **Day 20 (Tuesday, 22 Dec 2026):** *Chain-of-Thought + reasoning prompts; context engineering; evaluating prompt quality* — Compare CoT vs direct answer on 3 reasoning tasks.

---

## 🇮🇳 Hinglish Explanation (Easy Samajh)

- **Prompt Template kya hota hai?** Bilkul ek **reusable form** jisme `{customer_name}`, `{issue}` jaise placeholders hote hain. Baar-baar naya prompt likhne ke bajaye, bas variables fill karo aur prompt ready!
- **Prompt Chaining kya hai?** Ek bade mushkil kaam ko **2-3 chhote steps** mein todna — jahan **Step 1 ka output**, **Step 2 ka input** ban jaata hai.
- **Best Example:** Maan lo ek customer complaint aayi:
  1. **Step 1:** Pehla LLM call ticket se `{issue}` aur `{severity}` JSON mein nikalta hai.
  2. **Step 2:** Dusra LLM call us `{issue}` aur `{customer_name}` ko template mein daal kar ek polite reply email likhta hai!
  - Isse errors kam hote hain aur debug karna super easy ho jaata hai!

---

## 🖼️ Visual Badges, Image & Live Flow

![Templates](https://img.shields.io/badge/Prompts-Reusable_Templates-F59E0B?style=for-the-badge)
![Chaining](https://img.shields.io/badge/Workflow-2_Step_Chaining-38BDF8?style=for-the-badge)

![Day 19 Prompt Templates and Chaining Visualization](./output/day19_visual.png)

```mermaid
flowchart LR
    T1["📝 Template 1<br/>{ticket_text}"] --> L1["🧠 Step 1 LLM<br/>Extract Facts"]
    L1 --> J["📦 Validated JSON<br/>{issue, severity, eta_hours}"]
    J --> T2["📝 Template 2<br/>{customer_name, issue, eta_hours}"]
    T2 --> L2["🧠 Step 2 LLM<br/>Draft Customer Email"]
    L2 --> OUT["✅ Final Ready-to-Send Reply"]
```

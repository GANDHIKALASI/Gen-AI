# Day 16 — Prompt Engineering + Zero-Shot, One-Shot & Few-Shot

| Field | Details |
| :--- | :--- |
| **Date** | Friday, 18 Dec 2026 |
| **Topic** | What is prompt engineering? How LLMs interpret prompts + Zero-shot, one-shot, few-shot prompting |
| **Section** | 3. Prompt Engineering |
| **Status** | ✅ Done |
| **Daily Rule** | 90 mins (`30m` Learn + `45m` Build + `15m` Notes) |

---

## 📖 What I Studied

- **What Prompt Engineering Is:** Designing clear, structured inputs (instructions, context, examples, constraints, output format) so an LLM reliably produces the exact output your application needs.
- **How LLMs Interpret Prompts:** LLMs don't "read minds" — they treat your prompt as a **prefix to continue** based on patterns learned during pre-training and instruction fine-tuning. Ambiguous input = ambiguous continuation.
- **In-Context Learning (Zero / One / Few-Shot):** Teaching the model a task pattern directly inside the prompt **without changing any model weights**.

---

## 🛠️ What I Built — 3 Bad-to-Good Rewrites & Shot Comparison

### 1. Three Bad Prompts Rewritten into Good Prompts

| # | ❌ Bad Prompt (Vague) | ✅ Good Prompt (Clear Role, Task, Constraints, Format) |
| :---: | :--- | :--- |
| 1 | `"Explain RAG."` | `"Act as a senior AI engineer. Explain RAG in 3 bullet points for a backend developer, include 1 concrete example, and keep it under 80 words."` |
| 2 | `"Fix my Python code."` | `"Review this Python function for edge-case bugs and time complexity. Return: (1) root cause in 1 line, (2) fixed code block only."` |
| 3 | `"Write a cold email for AI tool."` | `"Write a 4-sentence B2B cold email to a SaaS CTO pitching an AI log analyzer. Tone: direct, no buzzwords, end with a 15-min demo question."` |

### 2. Zero-Shot vs. One-Shot vs. Few-Shot on the Same Task
Task: **Classify customer support ticket into `Sentiment | Priority`** for `"App crashed twice during checkout and charged me twice!"`

| Method | Examples Given | Output Reliability | Cost (Tokens) | Observed Behavior |
| :--- | :---: | :--- | :---: | :--- |
| **Zero-Shot** | `0` | Medium | Lowest | Sometimes returns full sentences instead of `Sentiment \| Priority` |
| **One-Shot** | `1` | High | Low | Follows the exact `Negative \| High` pattern |
| **Few-Shot** | `3` | Very High | Medium | Handles neutral/mixed edge cases (`Neutral \| Low`, `Negative \| High`) cleanly |

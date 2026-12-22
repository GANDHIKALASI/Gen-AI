# Day 20 — Chain-of-Thought, Context Engineering & Prompt Quality Evals

| Field | Details |
| :--- | :--- |
| **Date** | Tuesday, 22 Dec 2026 |
| **Topic** | Chain-of-Thought + reasoning prompts; context engineering; evaluating prompt quality |
| **Section** | 3. Prompt Engineering |
| **Status** | ✅ Done |
| **Daily Rule** | 90 mins (`30m` Learn + `45m` Build + `15m` Notes) |

---

## 📖 What I Studied

- **Chain-of-Thought (CoT) & Reasoning Prompts:** Asking an LLM to show intermediate steps (*"Think step by step"*) gives it working scratchpad tokens inside the context window, dramatically improving multi-step math, logic, and debugging accuracy.
- **Context Engineering:** Moving beyond "clever wording" to designing the **entire information environment** — system rules, memory, retrieved RAG chunks, tool schemas, and history — so the model has exact context without noise.
- **Evaluating Prompt Quality:** Never judge a prompt by "vibes" on 1 input. Measure accuracy, format compliance, latency, and cost across a repeatable test dataset.

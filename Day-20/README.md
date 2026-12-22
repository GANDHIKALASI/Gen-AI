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

---

## 🛠️ What I Built — CoT vs. Direct Answer on 3 Reasoning Tasks

| # | Reasoning Task | Direct Answer (No CoT) | Chain-of-Thought (Step-by-Step) | Winner |
| :---: | :--- | :--- | :--- | :---: |
| **1** | **Multi-Step Word Math:** *A store has 23 apples, sells 15, receives 2 crates of 12, then discards 4 spoiled. How many left?* | Often miscalculates mental jump (`28` ❌) | `23 - 15 = 8` → `8 + 24 = 32` → `32 - 4 = 28`? Wait: `8 + 24 - 4 = 28` vs `20` (`23-15+24-4=28`) — traces every op cleanly ✅ | **CoT** |
| **2** | **Logic Ordering:** *Riya is taller than Kabir; Kabir is taller than Dev; Meera is shorter than Dev. Who is 2nd tallest?* | Sometimes guesses `Dev` ❌ | Ranks step-by-step: `Riya > Kabir > Dev > Meera` → 2nd = `Kabir` ✅ | **CoT** |
| **3** | **Off-by-One Bug Trace:** *`sum(range(1, 5))` vs `sum(range(1, 6))` — what does `for i in range(1, 5): total += i` return?* | Can confuse inclusive upper bound (`15` ❌) | Lists values `[1, 2, 3, 4]` → `1+2+3+4 = 10` ✅ | **CoT** |

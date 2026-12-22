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
| **1** | **Multi-Step Word Math:** *A store has 23 apples, sells 15, receives 2 crates of 12, then discards 4 spoiled. How many left?* | Mental jump miscalculates (`20` ❌) | `23 - 15 = 8` → `8 + 24 = 32` → `32 - 4 = 28` ✅ | **CoT** |
| **2** | **Logic Ordering:** *Riya is taller than Kabir; Kabir is taller than Dev; Meera is shorter than Dev. Who is 2nd tallest?* | Sometimes guesses `Dev` ❌ | Ranks step-by-step: `Riya > Kabir > Dev > Meera` → 2nd = `Kabir` ✅ | **CoT** |
| **3** | **Off-by-One Bug Trace:** *`sum(range(1, 5))` vs `sum(range(1, 6))` — what does `for i in range(1, 5): total += i` return?* | Can confuse inclusive upper bound (`15` ❌) | Lists values `[1, 2, 3, 4]` → `1+2+3+4 = 10` ✅ | **CoT** |

---

## 🔑 Key Points

1. **CoT = Working Memory on Paper:** LLMs have fixed compute per token; CoT buys extra compute by writing intermediate steps into the context before committing to the final answer.
2. **Don't Overuse CoT Everywhere:** Simple classification/extraction doesn't need CoT — it adds output tokens and latency. Use CoT for math, logic, code, and multi-hop reasoning.
3. **Context Engineering > Prompt Tricks:** Feeding clean, minimal, well-structured context beats clever phrasing every time.
4. **Measure Every Prompt Change:** Run an eval set (`accuracy`, `format_pass_rate`, `avg_tokens`) so prompt edits don't silently break edge cases.

---

## 💻 Code / Output

- [code/cot_eval_demo.py](./code/cot_eval_demo.py) — Python evaluator comparing Direct Answer vs. Chain-of-Thought across 3 reasoning tasks against ground truth.
- [output/cot_vs_direct_eval.txt](./output/cot_vs_direct_eval.txt) — Verified accuracy report (`Direct: 1/3` vs `CoT: 3/3`).
- [output/day20_visual.png](./output/day20_visual.png) — Visual comparison of Direct vs. CoT and the Context Engineering + Eval loop.
- See [notes.md](./notes.md) for Zero-Shot CoT, Few-Shot CoT, and Context Engineering notes.

---

## ❓ Doubts

- None for Day 20.

---

## ➡️ Next Day

- **Day 21 (Wednesday, 23 Dec 2026):** *Prompt injection, jailbreaking, security & defensive strategies* — Try 3 injection attempts on your own app; then defend it.

---

## 🇮🇳 Hinglish Explanation (Easy Samajh)

- **Chain-of-Thought (CoT) kya hai?** Bilkul jaise maths exam mein **"rough work / step-by-step"** likhna! Agar LLM ko seedha final number poochoge, toh woh 1 token mein guess maarega aur galti kar sakta hai. Par jab tum bolte ho *"Step by step soch kar answer do"*, toh woh har step likh kar accurate final answer nikalta hai!
- **Context Engineering kya hai?** Sirf achhe words likhna kaafi nahi — model ko **sahi system rules + sahi RAG docs + sahi history** dena (bina kachra/noise ke) hi Context Engineering hai.
- **Prompt Quality Evaluate kaise karein?** Sirf 1 baar chala ke *"Mast chal raha hai"* mat maano — 10–50 test cases pe accuracy, JSON validity, aur token cost check karo!

---

## 🖼️ Visual Badges, Image & Live Flow

![CoT](https://img.shields.io/badge/Reasoning-Chain_of_Thought-10B981?style=for-the-badge)
![ContextEngineering](https://img.shields.io/badge/Design-Context_Engineering-38BDF8?style=for-the-badge)
![PromptEval](https://img.shields.io/badge/Quality-Prompt_Evals-F59E0B?style=for-the-badge)

![Day 20 Chain of Thought and Context Engineering Visualization](./output/day20_visual.png)

```mermaid
flowchart LR
    Q["❓ Reasoning Task"] --> M{"Use CoT?"}
    M -- "No (Direct)" --> D["⚡ 1-Step Guess<br/>Fast, error-prone on multi-step"]
    M -- "Yes (Step-by-Step)" --> S1["1️⃣ Step 1"] --> S2["2️⃣ Step 2"] --> S3["3️⃣ Step 3"] --> ANS["🎯 Accurate Final Answer"]
    D --> EV["📊 Prompt Eval Suite<br/>Accuracy + Format + Cost"]
    ANS --> EV
```

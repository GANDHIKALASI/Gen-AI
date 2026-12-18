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

---

## 🔑 Key Points

1. **Garbage In, Garbage Out:** Vague prompts force the LLM to guess your audience, length, and format — resulting in generic filler.
2. **Show, Don't Just Tell (Few-Shot):** Providing 2–5 diverse examples beats writing 10 lines of rules when you need strict formatting or edge-case consistency.
3. **Positive Instructions > Negative Rules:** Saying *"Return only valid JSON with keys `sentiment` and `priority`"* works better than *"Don't add extra text"*.
4. **Prompting First, Always:** Good zero/few-shot prompting solves ~70–80% of tasks before you ever need fine-tuning.

---

## 💻 Code / Output

- [code/prompt_shots_demo.py](./code/prompt_shots_demo.py) — Python script showcasing the 3 bad-to-good prompt rewrites and generating Zero-Shot, One-Shot, and Few-Shot prompts on the same ticket classification task.
- [output/prompt_comparison.txt](./output/prompt_comparison.txt) — Verified output from running `prompt_shots_demo.py`.
- [output/day16_visual.png](./output/day16_visual.png) — Visual comparison of Zero-Shot, One-Shot, Few-Shot, and Prompt Formula.
- See [notes.md](./notes.md) for the 6-part prompt anatomy and trade-off notes.

---

## ❓ Doubts

- None for Day 16.

---

## ➡️ Next Day

- **Day 17 (Saturday, 19 Dec 2026):** *Role / persona prompting + system vs user vs assistant messages + Instruction prompting + providing context & relevant information*.

---

## 🇮🇳 Hinglish Explanation (Easy Samajh)

- **Prompt Engineering kya hai?** LLM ko **exact aur clear instructions** dene ki kala, taaki woh guess na kare aur wahi output de jo tumhe chahiye.
- **LLM prompt ko kaise samajhta hai?** Model tumhare prompt ka next-word continuation karta hai. Agar tum likhoge `"Explain RAG"` toh woh 2-page lamba essay likh dega; par agar tum **Role + Audience + Format + Length** doge toh bilkul crisp answer milega!
- **Zero-Shot, One-Shot, Few-Shot ka simple matlab:**
  - **Zero-Shot:** Bina kisi example ke seedha kaam bolna (*"Is review ka sentiment batao"*).
  - **One-Shot:** **1 example** dikha kar pattern set karna (*"Late delivery -> Negative | High"*).
  - **Few-Shot:** **2–5 examples** dikhana taaki model mushkil aur edge-case inputs ko bhi bina galti sahi format mein classify kare!

---

## 🖼️ Visual Badges, Image & Live Flow

![PromptEngineering](https://img.shields.io/badge/Section_3-Prompt_Engineering-38BDF8?style=for-the-badge)
![FewShot](https://img.shields.io/badge/Technique-Zero_%7C_One_%7C_Few_Shot-10B981?style=for-the-badge)

![Day 16 Prompt Engineering Visualization](./output/day16_visual.png)

```mermaid
flowchart LR
    BAD["❌ Vague Prompt<br/>'Explain RAG.'"] --> ADD["🛠️ Add Structure<br/>Role + Task + Context + Format"]
    ADD --> S{"📚 Add Examples?"}
    S -- "0 Examples" --> ZS["⚡ Zero-Shot<br/>Fast, simple tasks"]
    S -- "1 Example" --> OS["🎯 One-Shot<br/>Locks output format"]
    S -- "2–5 Examples" --> FS["🏆 Few-Shot<br/>Best accuracy & edge cases"]
```

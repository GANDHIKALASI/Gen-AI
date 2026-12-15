# Day 13 — Pre-Training + Fine-Tuning

| Field | Details |
| :--- | :--- |
| **Date** | Tuesday, 15 Dec 2026 |
| **Topic** | Pre-training + fine-tuning |
| **Section** | 2. LLM Deep Dive |
| **Status** | ✅ Done |
| **Daily Rule** | 90 mins (`30m` Learn + `45m` Build + `15m` Notes) |

---

## 📖 What I Studied

- **Pre-Training (Building the Base Model):** Training a Transformer from scratch on trillions of tokens (web text, books, code) via self-supervised next-token prediction. Takes months and thousands of GPUs.
- **Fine-Tuning (SFT + LoRA / QLoRA):** Adapting a pre-trained model on thousands of curated `(prompt, ideal_response)` examples to master a specific format, tone, or narrow domain task.
- **Alignment (RLHF / DPO):** Teaching the fine-tuned model human preferences — helpfulness, honesty, and refusal of unsafe requests.
- **Engineering Rule:** Always try **Prompting → RAG → Fine-Tuning → Pre-Training** in that exact order!

---

## 🛠️ What I Built — When to Prompt vs. Fine-Tune vs. Pre-Train

| Approach | When to Use It | Data & Cost | Real-World Example |
| :--- | :--- | :--- | :--- |
| **1. Just Prompt (Zero/Few-Shot)** | General tasks, reasoning, summarization, extraction where frontier models already excel | 0–10 examples • Minutes • Lowest cost | Customer email drafting, JSON extraction, code review |
| **2. RAG (Prompt + Retrieval)** | Model needs **private, proprietary, or real-time changing knowledge** | Company docs/DB • Hours • Low cost | Internal HR/policy Q&A bot, live product support |
| **3. Fine-Tune (SFT / LoRA)** | Need **consistent style, strict output format, lower latency**, or a smaller model beating a larger one on 1 narrow task | 500–50K labeled pairs • Hours–Days • Medium cost | Custom SQL dialect generator, brand-voice support bot |
| **4. Pre-Train (From Scratch)** | Building a foundation model for a **brand-new modality/language** or massive proprietary corpus (rare!) | Trillions of tokens • Months • Millions USD | AlphaFold / DNA language model, sovereign foundation LLM |

---

## 🔑 Key Points

1. **Fine-Tuning Is for Behavior, RAG Is for Knowledge:** Don't fine-tune a model just to memorize company PDFs that change weekly — use **RAG** for facts and **Fine-Tuning** for style/format/task precision.
2. **LoRA / QLoRA Makes Fine-Tuning Accessible:** Instead of updating all 8B parameters, LoRA freezes base weights and trains tiny `<1%` adapter matrices on a single GPU.
3. **Never Pre-Train Unless Necessary:** Almost 99% of AI engineering products succeed with Prompting + RAG + optional LoRA fine-tuning.
4. **Eval Dataset Comes First:** You cannot fine-tune well without a clean, high-quality evaluation set to prove the fine-tuned model actually beats prompting.

---

## 💻 Code / Output

- [code/training_decision_helper.py](./code/training_decision_helper.py) — Python decision-tree helper recommending `Prompting`, `RAG`, `Fine-Tuning (LoRA)`, or `Pre-Training` across 6 real-world scenarios.
- [output/decision_matrix.txt](./output/decision_matrix.txt) — Verified output from running `training_decision_helper.py`.
- [output/day13_visual.png](./output/day13_visual.png) — Visual diagram of the 3-stage training lifecycle and engineering decision ladder.
- See [notes.md](./notes.md) for LoRA, QLoRA, SFT, and RLHF/DPO notes.

---

## ❓ Doubts

- None for Day 13.

---

## ➡️ Next Day

- **Day 14 (Wednesday, 16 Dec 2026):** *Inference — how an LLM generates a response, step by step* — Trace one prompt through generation.

---

## 🇮🇳 Hinglish Explanation (Easy Samajh)

- **Pre-Training vs Fine-Tuning ka simple school analogy:**
  - **Pre-Training = School + College (General Education):** Model trillions of words padh kar general world knowledge aur language seekhta hai (`Base Model`). Yeh bahut mehenga hai (crores of rupees & months).
  - **Fine-Tuning = Job-Specific Training (Specialization):** Already smart model ko thousands of exact examples dikha kar kisi **ek kaam** (jaise medical notes, SQL, ya brand tone) mein expert banana (`SFT / LoRA`).
  - **Prompting = Open-Book Instructions:** Bina model ki weights change kiye, bas achha prompt aur context (RAG) dekar kaam nikalna!
- **Best Rule:** Pehle **Prompt** try karo → agar company ke private docs chahiye toh **RAG** lagao → agar exact style/format/latency fix karni ho toh **Fine-Tuning (LoRA)** karo → **Pre-Training** tabhi jab tum OpenAI/Google jaisa naya base model bana rahe ho!

---

## 🖼️ Visual Badges, Image & Live Flow

![PreTraining](https://img.shields.io/badge/Stage_1-Pre_Training-EF4444?style=for-the-badge)
![FineTuning](https://img.shields.io/badge/Stage_2-SFT_%26_LoRA-F59E0B?style=for-the-badge)
![Prompting](https://img.shields.io/badge/Try_First-Prompt_%26_RAG-10B981?style=for-the-badge)

![Day 13 Pre-Training and Fine-Tuning Visualization](./output/day13_visual.png)

```mermaid
flowchart TD
    START["🎯 New GenAI Use Case"] --> P["1️⃣ Try Prompting (Zero / Few-Shot)"]
    P -- "Works well?" --> DONE["✅ Ship It!"]
    P -- "Needs private/live facts" --> RAG["2️⃣ Add RAG (Vector DB Retrieval)"]
    RAG -- "Works well?" --> DONE
    RAG -- "Need strict style, format,<br/>or smaller/faster model" --> FT["3️⃣ Fine-Tune (SFT + LoRA / QLoRA)"]
    FT -- "Works well?" --> DONE
    FT -- "New modality / trillions<br/>of proprietary tokens" --> PT["4️⃣ Pre-Train from Scratch (Rare)"]
```

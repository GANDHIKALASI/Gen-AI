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

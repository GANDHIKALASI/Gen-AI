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

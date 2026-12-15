# Day 13 Notes — Pre-Training + Fine-Tuning

## 1. The 3-Stage LLM Training Lifecycle

1. **Pre-Training (Self-Supervised):**
   - Data: Trillions of raw tokens (web, code, books, papers).
   - Objective: Next-token prediction (`cross-entropy loss`).
   - Output: **Base Model** (knows facts and grammar, but just completes text rather than answering questions cleanly).
2. **Supervised Fine-Tuning (SFT):**
   - Data: 1K–100K high-quality `(instruction, response)` pairs.
   - Output: **Instruct / Chat Model** that follows user commands.
3. **Preference Alignment (RLHF / DPO):**
   - Data: `(prompt, chosen_response, rejected_response)` human/AI rankings.
   - Output: **Aligned Assistant** (helpful, concise, refuses harmful requests).

---

## 2. LoRA & QLoRA (Parameter-Efficient Fine-Tuning)

- **Full Fine-Tuning:** Updates all weights (`8B` params) + optimizer states → needs massive multi-GPU VRAM.
- **LoRA (Low-Rank Adaptation):** Freezes the base weights and injects tiny trainable rank-decomposition matrices (`A` and `B`, often `<1%` of params).
- **QLoRA:** Loads the frozen base model in **4-bit (`INT4`)** and trains 16-bit LoRA adapters → lets you fine-tune a `7B–8B` model on a single 16–24 GB GPU!

---

## 3. RAG vs. Fine-Tuning (Interview Rule)

- **Use RAG** when the problem is *"the model doesn't know our latest docs / private database / yesterday's updates."*
- **Use Fine-Tuning** when the problem is *"the model knows enough, but I need strict output formatting, domain tone, or a smaller/cheaper model to match a flagship model."*

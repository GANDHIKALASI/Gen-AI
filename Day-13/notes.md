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

# Day 15 — Temperature, Top-K, Top-P, Max Output Tokens & Determinism

| Field | Details |
| :--- | :--- |
| **Date** | Thursday, 17 Dec 2026 |
| **Topic** | Temperature, Top-K, Top-P, max output tokens, deterministic vs non-deterministic |
| **Section** | 2. LLM Deep Dive |
| **Status** | ✅ Done |
| **Daily Rule** | 90 mins (`30m` Learn + `45m` Build + `15m` Notes) |

---

## 📖 What I Studied

- **Temperature (`0.0` to `2.0`):** Scales raw logits before Softmax (`logits / T`). Low temperature sharpens probabilities (focused/predictable); high temperature flattens them (creative/random).
- **Top-K Sampling:** Keeps only the top `K` highest-probability tokens (e.g., `K = 40`) and zeros out the long tail.
- **Top-P (Nucleus Sampling):** Dynamically keeps the smallest set of top tokens whose cumulative probability reaches `P` (e.g., `P = 0.90`).
- **Max Output Tokens:** Hard cap on how many tokens the model may generate in one response (controls cost, latency, and prevents runaway loops).
- **Deterministic vs. Non-Deterministic:** `temperature = 0` (greedy decoding) gives repeatable answers; `temperature > 0` samples randomly across valid tokens (varying each run unless a fixed `seed` is used).

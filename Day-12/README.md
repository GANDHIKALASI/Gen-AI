# Day 12 — Model Parameters, Weights & Biases

| Field | Details |
| :--- | :--- |
| **Date** | Monday, 14 Dec 2026 |
| **Topic** | Model parameters, weights & biases |
| **Section** | 2. LLM Deep Dive |
| **Status** | ✅ Done |
| **Daily Rule** | 90 mins (`30m` Learn + `45m` Build + `15m` Notes) |

---

## 📖 What I Studied

- **Parameters vs. Weights vs. Biases:** In neural networks and LLMs, **parameters** are all the learnable numbers inside the model — mainly **weights** (connection strengths / multipliers) and **biases** (baseline offsets).
- **What `7B` or `70B` Means:** A `7B` model (like Llama-3-8B or Mistral-7B) has ~7 billion learned weights and biases stored across its embedding, attention (`Q, K, V, O`), and feed-forward layers.
- **Precision & Memory (Quantization):** Each parameter takes memory depending on precision — `FP32` (4 bytes), `FP16/BF16` (2 bytes), or `INT4` (0.5 bytes), which directly determines whether a model fits on a laptop or requires an A100/H100 GPU.

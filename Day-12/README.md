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

---

## 🛠️ What I Built — Tiny Example & LLM VRAM Table

### 1. Tiny Example: Predicting House Price with 1 Neuron

Formula: `price = (w1 * sqft) + (w2 * bedrooms) + b`

Suppose after training:
- **Weights (`w1`, `w2`):** `w1 = 0.05` (lakhs per sqft), `w2 = 8.0` (lakhs per bedroom)
- **Bias (`b`):** `b = 5.0` (base land/registration value even before rooms)
- **Total Parameters:** `2 weights + 1 bias = 3 parameters`

> **Takeaway:** Every **weight** and **bias** is a **parameter** — `Parameters = Weights + Biases` (plus small norm scales).

### 2. LLM Parameter Count vs. Weight Memory (VRAM)

| Model Scale | Parameters | `FP32` (4 B) | `FP16 / BF16` (2 B) | `INT4` Quantized (0.5 B) |
| :--- | :---: | :---: | :---: | :---: |
| **Phi-3 Mini** | `3.8B` | ~15.2 GB | ~7.6 GB | ~1.9 GB (Laptop / Mobile) |
| **Llama-3 / Mistral** | `7B–8B` | ~28–32 GB | ~14–16 GB | ~3.5–4.0 GB (8 GB GPU / Mac) |
| **Llama-3 Large** | `70B` | ~280 GB | ~140 GB | ~35 GB (2×24 GB or 1×48 GB GPU) |

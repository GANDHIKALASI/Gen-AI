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

---

## 🔑 Key Points

1. **Weights Control Importance:** Large positive weight = strong positive influence; near-zero weight = feature ignored; negative weight = suppresses output.
2. **Bias Shifts the Threshold:** Without bias (`b`), a neuron's line must pass through `(0, 0)`. Bias gives the model flexibility to shift outputs up or down.
3. **Parameters ≠ Hyperparameters:** Parameters (`w`, `b`) are **learned** during training; hyperparameters (`learning_rate`, `temperature`, `top_p`) are **set by engineers**.
4. **Quantization Shrinks VRAM:** Converting weights from `FP16` (16-bit) to `INT4` (4-bit) cuts memory by **4×** so 7B–8B models run locally on laptops.

---

## 💻 Code / Output

- [code/params_weights_demo.py](./code/params_weights_demo.py) — Python script counting weights, biases, and total parameters for a tiny 2-layer network, plus computing VRAM for `3.8B`, `8B`, and `70B` models.
- [output/params_summary.txt](./output/params_summary.txt) — Verified output from running `params_weights_demo.py`.
- [output/day12_visual.png](./output/day12_visual.png) — Visual diagram of weights, biases, hyperparameters, and 7B VRAM sizing.
- See [notes.md](./notes.md) for detailed parameter-counting formulas.

---

## ❓ Doubts

- None for Day 12.

---

## ➡️ Next Day

- **Day 13 (Tuesday, 15 Dec 2026):** *Pre-training + fine-tuning* — List when to pre-train, fine-tune, or just prompt.

---

## 🇮🇳 Hinglish Explanation (Easy Samajh)

- **Weights (`w`), Bias (`b`), aur Parameters mein kya farq hai?**
  - **Weight (`w`):** Har input ki **importance** (kitna weightage dena hai). Jaise exam mein Maths ke marks ko `0.7` weight aur Attendance ko `0.3` weight.
  - **Bias (`b`):** Ek **starting baseline** number (e.g., `+5` bonus marks) jo output ko upar ya neeche shift karta hai.
  - **Parameters:** `Weights + Biases` ko milakar total **Parameters** kehte hain! Jab log bolte hain **"Llama-3 8B"**, uska matlab model ke andar **8 Billion** learned numbers (weights + biases) save hain.
- **Best Example (Quantization / VRAM):** Ek `7B` model ko agar full `FP16` (2 bytes/param) mein chalao toh ~14 GB RAM/VRAM lagta hai, par `INT4` (4-bit) quantization se wahi model sirf **~3.5 GB** mein tumhare laptop pe chal jaata hai!

---

## 🖼️ Visual Badges, Image & Live Flow

![Parameters](https://img.shields.io/badge/Parameters-Weights_%2B_Biases-38BDF8?style=for-the-badge)
![Quantization](https://img.shields.io/badge/VRAM-FP16_vs_INT4-10B981?style=for-the-badge)

![Day 12 Parameters Weights and Biases Visualization](./output/day12_visual.png)

```mermaid
flowchart LR
    X["📥 Inputs (x1, x2)"] --> MUL["✖️ Multiply by Weights (w1, w2)<br/>Learned Importance"]
    MUL --> ADD["➕ Add Bias (b)<br/>Baseline Offset"]
    ADD --> ACT["⚡ Activation / LayerNorm"]
    ACT --> P["📦 Total Parameters = Σ(Weights + Biases)<br/>e.g. 7B–70B+ Learned Numbers"]
```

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

---

## 🛠️ What I Built — Same Prompt, 3 Temperatures Experiment

Prompt: **`"Write a 1-line tagline for an AI study tracker:"`**

| Temperature | Mode | Sampled Output Behavior (3 Runs) | Best Used For |
| :---: | :--- | :--- | :--- |
| **`T = 0.0`** | **Deterministic (Greedy)** | Identical every run: `"Build daily AI mastery, one focused day at a time."` | JSON extraction, SQL, classification, unit tests, RAG facts |
| **`T = 0.7`** | **Balanced (Default)** | Slight natural variety across runs; coherent and engaging | Chatbots, blog intros, study notes, explanations |
| **`T = 1.5`** | **High Creativity / Risky** | Wild, unexpected wordings (and occasional off-topic drift) | Brainstorming names, poetry, fiction (pair with `top_p=0.9`) |

### Sampling Controls Summary

| Parameter | What It Controls | Typical Range |
| :--- | :--- | :--- |
| `temperature` | Sharpness vs. flatness of probability curve | `0.0` (exact) → `0.7` (balanced) → `1.2+` (wild) |
| `top_k` | Fixed count of top candidate tokens kept | `1` (greedy) to `40–50` |
| `top_p` | Cumulative probability cutoff (nucleus) | `0.85` – `0.95` |
| `max_output_tokens` | Maximum generated tokens allowed | `128` – `4096+` |

---

## 🔑 Key Points

1. **Order of Operations:** `Logits → Divide by Temperature → Top-K Filter → Top-P Filter → Softmax → Sample Token`.
2. **Use `temperature = 0.0` for Engineering Tasks:** Structured JSON, tool calls, SQL, and evaluation benchmarks need deterministic, repeatable outputs.
3. **Top-P Adapts Better Than Top-K:** When a model is confident (1 obvious word), `Top-P = 0.9` keeps only 1–2 tokens; when uncertain, it keeps 20+ tokens automatically.
4. **Section 2 Complete!** Days 8–15 covered Language Models, Tokenization, Embeddings, Context Windows, Transformers, Attention, Parameters/Weights, Pre-training/Fine-tuning, Inference, and Sampling Controls.

---

## 💻 Code / Output

- [code/sampling_experiment.py](./code/sampling_experiment.py) — Python experiment comparing `T=0.0`, `T=0.7`, and `T=1.5` (with `top_k` and `top_p` filtering) across 3 runs of the same prompt.
- [output/temperature_comparison.txt](./output/temperature_comparison.txt) — Verified output from running `sampling_experiment.py`.
- [output/day15_visual.png](./output/day15_visual.png) — Probability bar charts for `T=0.0`, `T=0.7`, and `T=1.5`.
- See [notes.md](./notes.md) for recommended production presets and Section 2 wrap-up.

---

## ❓ Doubts

- None for Day 15.

---

## ➡️ Next Day

- **Day 16 (Friday, 18 Dec 2026) — Section 3: Prompt Engineering:** *What is prompt engineering? How LLMs interpret prompts + Zero-shot, one-shot, few-shot prompting*.

---

## 🇮🇳 Hinglish Explanation (Easy Samajh)

- **Temperature kya hai?** Model ke **mood / creativity knob**!
  - `T = 0.0` (**Deterministic**): Bilkul strict topper — har baar wahi #1 safest answer dega. JSON, SQL, ya coding ke liye best!
  - `T = 0.7` (**Balanced**): Natural aur smart — thodi variety ke saath accurate reply (chatbots ke liye best).
  - `T = 1.5` (**Creative / Wild**): Kam probability wale words ko bhi chance deta hai — brainstorming aur stories mein mast, par kabhi-kabhi topic se bhatak sakta hai!
- **Top-K vs Top-P:**
  - **Top-K:** Sirf top `K` words (e.g. top 40) rakho, baaki sab hata do.
  - **Top-P:** Top se utne words rakho jinka total probability `P` (e.g. `90%`) ho jaaye — yeh smart hai kyunki jab answer obvious ho toh 1-2 word hi rakhta hai!
- **Max Output Tokens:** Jawab ki **maximum length limit** taaki bill aur time control mein rahe.

---

## 🖼️ Visual Badges, Image & Live Flow

![Temperature](https://img.shields.io/badge/Decoding-Temperature_0.0_to_1.5-38BDF8?style=for-the-badge)
![TopP](https://img.shields.io/badge/Sampling-Top_K_%26_Top_P-10B981?style=for-the-badge)
![Section2](https://img.shields.io/badge/Section_2-LLM_Deep_Dive_Complete-8B5CF6?style=for-the-badge)

![Day 15 Temperature Top-K Top-P Visualization](./output/day15_visual.png)

```mermaid
flowchart LR
    L["📊 Raw Logits<br/>[4.0, 3.2, 2.5, 1.4, 0.8]"] --> T{"🌡️ Temperature?"}
    T -- "T = 0.0 (Greedy)" --> DET["🎯 Pick Argmax<br/>100% Deterministic"]
    T -- "T > 0 (e.g. 0.7 / 1.5)" --> SC["➗ Scale: logits / T"]
    SC --> TK["✂️ Top-K & Top-P Filter<br/>Drop low-probability tail"]
    TK --> SM["🎲 Softmax & Sample<br/>Non-deterministic choice"]
    DET --> CAP{"📏 < max_output_tokens?"}
    SM --> CAP
```

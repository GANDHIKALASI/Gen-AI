# Day 15 Notes — Temperature, Top-K, Top-P & Determinism

## 1. How Temperature Scales Probabilities

Before Softmax turns logits $z_i$ into probabilities $p_i$, logits are divided by temperature $T$:

$$p_i = \frac{\exp(z_i / T)}{\sum_j \exp(z_j / T)}$$

- **$T = 0.0$ (Greedy):** Equivalent to $\arg\max(z_i)$. Always picks the single highest-scoring token → **deterministic**.
- **$0 < T < 1$ (Sharp):** Amplifies gaps between high and low logits → safer, more predictable.
- **$T > 1$ (Flat):** Shrinks gaps between logits → boosts rare tokens → **creative but higher hallucination risk**.

---

## 2. Top-K vs. Top-P (Nucleus Sampling)

- **Top-K:** Sort tokens by probability, keep top `K`, re-normalize. Weakness: `K=40` is fixed even when only 1 word makes sense (or 100 words are plausible).
- **Top-P:** Sort tokens by probability, keep the smallest subset whose probabilities sum to $\ge P$ (e.g. `0.90`). Adapts dynamically to model confidence!
- **Best Practice:** Tune **either** `temperature` OR `top_p` primarily (keep `top_p=0.95` or `1.0` when tuning `temperature`).

---

## 3. Recommended Production Presets

| Task Type | `temperature` | `top_p` | Why |
| :--- | :---: | :---: | :--- |
| **JSON / SQL / Code / Extraction** | `0.0` – `0.1` | `1.0` | Maximum accuracy & repeatability |
| **RAG Q&A / Customer Support** | `0.2` – `0.4` | `0.9` | Grounded in context, slight phrasing smoothness |
| **General Chat / Tutoring** | `0.6` – `0.7` | `0.9` | Natural, engaging, balanced |
| **Brainstorming / Creative Writing** | `0.9` – `1.2` | `0.95` | Diverse ideas without breaking grammar |

---

## 4. Section 2 Wrap-Up (Days 8–15: LLM Deep Dive)

- Tokenization (BPE) → Vocabulary & Embeddings → Context Windows → Transformers & Self-Attention → Parameters/Weights → Pre-training/Fine-tuning → Prefill/Decode Inference → Temperature/Top-K/Top-P Sampling.
- Ready for **Section 3: Prompt Engineering** starting Day 16!

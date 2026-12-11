# Day 09 Notes — Vocabulary, Embeddings & Context Window

## 1. Vocabulary in LLMs

- An LLM's **vocabulary** ($V$) is the complete list of unique subword tokens learned by its tokenizer (e.g., GPT-4 `cl100k_base` ≈ 100K tokens; `o200k_base` ≈ 200K; Llama 3 ≈ 128K).
- Every token is mapped to an integer ID `0 .. V-1`.
- The embedding table is simply a matrix of shape `(V, d_model)` — one vector of length `d_model` per token in the vocabulary.

---

## 2. Embeddings — Intuition & Cosine Similarity

- **Why vectors?** Computers cannot do geometry on integer IDs (`ID 501` vs `ID 502` has no semantic meaning). Embeddings place tokens/sentences in a continuous space where **direction = meaning**.
- **Cosine Similarity:** Measures the angle between two vectors $\mathbf{A}$ and $\mathbf{B}$:

$$\text{cosine\_similarity}(\mathbf{A}, \mathbf{B}) = \frac{\mathbf{A} \cdot \mathbf{B}}{\|\mathbf{A}\| \|\mathbf{B}\|}$$

- Range: `-1.0` (opposite) to `1.0` (identical meaning).
- Classic vector arithmetic intuition: `king - man + woman ≈ queen`.

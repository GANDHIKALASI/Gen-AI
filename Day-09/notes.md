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

---

## 3. Context Window & Context Length

- **Context Window:** Maximum total tokens `(system_prompt + history + user_prompt + generated_output)` processed in one forward pass.
- **Typical Sizes:** `8K` (older/small), `128K` (GPT-4o / Llama 3.1), `200K` (Claude), `1M–2M` (Gemini).

### What Breaks When Context Overflows?
1. **Hard API Error (`400 Bad Request`):** Strict APIs reject the call when `input_tokens + max_tokens > context_limit`.
2. **Silent Left-Truncation:** Some chat wrappers drop the oldest tokens — which often deletes your **system prompt** or **original instructions**!
3. **Output Truncation:** If input fills 98% of the window, the reply gets cut off mid-sentence (`finish_reason="length"`).
4. **Latency & Cost Spike:** Self-attention scales quadratically ($O(N^2)$) with sequence length during prefill, and KV-cache memory grows linearly.

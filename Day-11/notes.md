# Day 11 Notes — Attention Mechanism Intuition

## 1. Plain-Words Intuition

Before attention, models read words in order and struggled to connect a pronoun at word 15 back to a noun at word 2.
**Self-Attention** lets every token look directly at every other token in **one step** and decide how much weight to give each one.

### The 4-Step Recipe (Scaled Dot-Product Attention)

$$\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{Q K^T}{\sqrt{d_k}}\right) V$$

1. **Create Q, K, V:** Each token's embedding is projected into a **Query** (what it seeks), **Key** (what it offers), and **Value** (its content).
2. **Compute Similarity (`Q · Kᵀ`):** High dot product = strong match between Query and Key.
3. **Scale & Softmax (`÷ √d_k → softmax`):** Turns raw scores into clean probability weights summing to `1.0` (`100%`).
4. **Weighted Sum (`× V`):** Multiplies each token's Value by its attention weight and sums them into a context-aware representation.

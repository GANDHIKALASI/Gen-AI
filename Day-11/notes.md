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

---

## 2. Why Multi-Head Attention?

- A single attention head might focus on just one relationship (e.g., pronoun → noun).
- **Multi-Head Attention** runs 8, 16, 32, or 64+ attention heads in parallel, each learning a different pattern:
  - Head 1: Subject ↔ Verb agreement
  - Head 2: Pronoun ↔ Antecedent (`"it"` → `"animal"`)
  - Head 3: Negation / modifiers (`"didn't"` → `"cross"`)
  - Head 4: Code brackets / indentation scope

---

## 3. Causal Masking (Decoder-Only LLMs)

- During next-token prediction, token #5 (`"street"`) **must not peek** at token #7 (`"it"`).
- Causal masking sets future attention scores to $-\infty$ before Softmax, making future weights `0.0`.

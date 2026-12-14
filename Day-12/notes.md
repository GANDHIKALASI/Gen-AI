# Day 12 Notes — Model Parameters, Weights & Biases

## 1. Weights, Biases & Parameters

For a single linear layer with $n_{in}$ inputs and $n_{out}$ outputs:

$$\mathbf{y} = \mathbf{W}\mathbf{x} + \mathbf{b}$$

- **Weights ($\mathbf{W}$):** Matrix of shape `(n_out, n_in)` → `n_in * n_out` numbers.
- **Biases ($\mathbf{b}$):** Vector of shape `(n_out,)` → `n_out` numbers.
- **Total Parameters:** `(n_in * n_out) + n_out`.

### Parameters vs. Hyperparameters (Interview Favorite)
- **Parameters:** Learned from data via gradient descent + backpropagation (`W`, `b`, LayerNorm scale/shift).
- **Hyperparameters:** Set by the engineer *before* training or inference (`learning_rate`, `batch_size`, `n_layers`, `d_model`, `temperature`, `top_p`).

---

## 2. Where Do Billions of Parameters Live in an LLM?

1. **Token Embedding Table:** `vocab_size × d_model`
2. **Transformer Blocks (`× N_layers`):**
   - Attention projections (`Q`, `K`, `V`, `O`): `4 × d_model²`
   - Feed-Forward Network (FFN / SwiGLU): `~8 × d_model²` to `12 × d_model²`
3. **Output LM Head:** `d_model × vocab_size` (often weight-tied with embeddings).

---

## 3. Quick VRAM Rule of Thumb (Weights Only)

$$\text{Weight Memory (GB)} \approx \text{Params (in Billions)} \times \text{Bytes per Param}$$

- `FP32` = `4` bytes/param → `7B × 4 = 28 GB`
- `FP16 / BF16` = `2` bytes/param → `7B × 2 = 14 GB`
- `INT8` = `1` byte/param → `7B × 1 = 7 GB`
- `INT4` = `0.5` bytes/param → `7B × 0.5 = 3.5 GB` (+ ~20% overhead for KV-cache & activations).

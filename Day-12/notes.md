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

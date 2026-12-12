# Day 10 Notes — Transformer Architecture (High-Level Overview)

## 1. Block-by-Block Flow Inside a Transformer

1. **Tokenization & Input Embeddings:** Converts token IDs into dense vectors of size `d_model` (e.g., 4096).
2. **Positional Encoding:** Adds position information (`sin/cos` in the original 2017 paper, or **RoPE** — Rotary Position Embeddings — in modern LLMs like Llama/Qwen/Gemini).
3. **Multi-Head Self-Attention:** Lets every token look at other tokens in the sequence to gather context (multiple heads learn different relationships simultaneously — syntax, pronouns, code brackets, etc.).
4. **Add & LayerNorm (Residual Connection):** `LayerNorm(x + Sublayer(x))` stabilizes training across dozens of stacked layers.
5. **Feed-Forward Network (FFN / MLP):** Applies a position-wise 2-layer neural net (`d_model -> 4*d_model -> d_model`) to transform and store factual/semantic patterns per token.
6. **Linear + Softmax Head:** Projects the final hidden vector to vocabulary size (`d_model -> vocab_size`) and turns logits into next-token probabilities.

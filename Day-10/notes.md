# Day 10 Notes — Transformer Architecture (High-Level Overview)

## 1. Block-by-Block Flow Inside a Transformer

1. **Tokenization & Input Embeddings:** Converts token IDs into dense vectors of size `d_model` (e.g., 4096).
2. **Positional Encoding:** Adds position information (`sin/cos` in the original 2017 paper, or **RoPE** — Rotary Position Embeddings — in modern LLMs like Llama/Qwen/Gemini).
3. **Multi-Head Self-Attention:** Lets every token look at other tokens in the sequence to gather context (multiple heads learn different relationships simultaneously — syntax, pronouns, code brackets, etc.).
4. **Add & LayerNorm (Residual Connection):** `LayerNorm(x + Sublayer(x))` stabilizes training across dozens of stacked layers.
5. **Feed-Forward Network (FFN / MLP):** Applies a position-wise 2-layer neural net (`d_model -> 4*d_model -> d_model`) to transform and store factual/semantic patterns per token.
6. **Linear + Softmax Head:** Projects the final hidden vector to vocabulary size (`d_model -> vocab_size`) and turns logits into next-token probabilities.

---

## 2. Why Decoder-Only Won for Modern LLMs

- **Simpler Unified Training:** One objective — predict the next token on massive web/code corpora — scales cleanly across trillions of tokens.
- **KV-Cache Efficiency:** During autoregressive generation, past `Key` and `Value` vectors are cached so each new token only computes attention against cached history.
- **In-Context Learning:** Prompting, few-shot examples, and RAG all work naturally by placing context before the generation prefix.

---

## 3. Quick Architecture Cheat-Sheet

| Variant | Masking | Classic Models | Primary Use |
| :--- | :--- | :--- | :--- |
| **Encoder-Only** | Unmasked (full sentence) | BERT, DeBERTa | Embeddings, classification, reranking |
| **Decoder-Only** | Causal mask (no peeking ahead) | GPT-4o, Claude, Gemini, Llama | Chat, coding, reasoning, agents |
| **Encoder–Decoder** | Unmasked Enc + Causal Dec | T5, BART, Whisper | Translation, speech-to-text, seq2seq |

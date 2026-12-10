# Day 08 — Language Models, Next-Token Prediction & Tokenization

| Field | Details |
| :--- | :--- |
| **Date** | Thursday, 10 Dec 2026 |
| **Topic** | What is a language model? How ChatGPT-like apps work + Next-token prediction + tokens & tokenization |
| **Section** | 2. LLM Deep Dive |
| **Status** | ✅ Done |
| **Daily Rule** | 90 mins (`30m` Learn + `45m` Build + `15m` Notes) |

---

## 📖 What I Studied

- **What a Language Model Is:** A probability model over sequences of tokens — given the previous tokens, it predicts a probability distribution for the **next token**.
- **How ChatGPT-Like Apps Work:** LLMs themselves are **stateless**. The chat app stores conversation history in a database/session, packs `[system + history + new user message]` into a single prompt, calls the model API, and streams back the generated tokens.
- **Next-Token Prediction (Autoregressive Loop):** The model generates **one token at a time**, appends it to the sequence, and repeats until it outputs a stop token (`<|endoftext|>` / `EOS`).
- **Tokens & Tokenization:** Text is split into **subword tokens** (using BPE / Byte-Pair Encoding) before entering the model — not raw characters and not always whole words (`1 token ≈ 4 English characters` or `~0.75 words`).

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

---

## 🛠️ What I Built — App Flow & 5-Sentence Tokenization

### 1. ChatGPT-Like App Flow (`UI → API → Model → Reply`)

```text
[1. User UI]  --->  [2. Backend API]  --->  [3. Tokenizer]  --->  [4. LLM (Next-Token Loop)]
   types               attaches chat           splits text           predicts 1 token at a time
   prompt              history + system        into token IDs        and streams reply back to UI
```

### 2. Tokenized 5 Sample Sentences (`tokenizer_demo.py`)

| # | Sentence | Words | Chars | Subword Tokens (est.) | Why? |
| :---: | :--- | :---: | :---: | :---: | :--- |
| 1 | `Hello world!` | 2 | 12 | 3 | Common words + punctuation (`Hello`, ` world`, `!`) |
| 2 | `Generative AI predicts the next token.` | 6 | 38 | 8 | Common English words + rare/compound splits + `.` |
| 3 | `def add(a, b): return a + b` | 6 | 27 | 12 | Code symbols `(`, `,`, `):`, `+` become separate tokens |
| 4 | `Tokenization splits "unbelievable" into subwords.` | 5 | 49 | 11 | Long/prefixed words split (`un`, `believ`, `able`) |
| 5 | `API cost = input_tokens + output_tokens 🚀` | 6 | 42 | 13 | Underscores, `=`, `+`, and emoji `🚀` add extra tokens |

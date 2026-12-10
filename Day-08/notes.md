# Day 08 Notes — Language Models, Next-Token Prediction & Tokenization

## 1. What Is a Language Model?

A language model learns the statistical structure of language by estimating:

$$P(t_n \mid t_1, t_2, \dots, t_{n-1})$$

Given a sequence of previous tokens, the model outputs a probability score for every token in its vocabulary (e.g., 50K–128K+ possible tokens) and picks/samples the next one.

---

## 2. Next-Token Prediction Loop (Autoregressive)

Example prompt: `"The sky is"`
1. Model predicts `"blue"` (highest probability) → new context: `"The sky is blue"`
2. Model predicts `"."` → new context: `"The sky is blue."`
3. Model predicts `<EOS>` (End of Sequence) → generation stops.

Every reply — whether a 1-line answer or a 200-line Python script — is built **one token at a time** in this loop.

---

## 3. How ChatGPT-Like Apps Work (Stateless API)

- An LLM API does **not** remember previous requests on its own.
- The **application backend** maintains the `messages` list (`system`, `user`, `assistant`) in memory/DB and sends the full conversation context with every new request.
- Responses are typically delivered via **SSE (Server-Sent Events)** streaming so users see tokens appear live.

---

## 4. Tokenization Approaches Compared

| Approach | Example (`"playing"`) | Pros | Cons |
| :--- | :--- | :--- | :--- |
| **Character-level** | `['p','l','a','y','i','n','g']` | Tiny vocab, no OOV words | Very long sequences, slow |
| **Word-level** | `['playing']` | Short sequences | Huge vocab, fails on typos/new words |
| **Subword (BPE / Unigram)** | `['play', 'ing']` | Best balance of vocab size & sequence length | Uncommon words/code/emojis split into more tokens |

### Rules of Thumb
- `1 token ≈ 4 characters` in English (roughly `0.75 words`).
- `100 tokens ≈ 75 words`.
- Leading spaces are often part of the token (e.g. `" world"` ≠ `"world"`).

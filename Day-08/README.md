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

---

## 🔑 Key Points

1. **LLMs Are Stateless:** ChatGPT remembers your conversation only because the app resends the message history on every turn.
2. **Next-Token Prediction:** Even complex reasoning emerges from predicting one token at a time conditioned on everything before it.
3. **Why Subword Tokenization (BPE)?** Character tokens make sequences too long; whole-word tokens explode vocabulary size on typos/new words. Subwords balance both.
4. **Tokens Drive Cost & Latency:** API billing and context limits are measured in **tokens**, not words — code, JSON, emojis, and non-English scripts use more tokens per word.

---

## 💻 Code / Output

- [code/tokenizer_demo.py](./code/tokenizer_demo.py) — Python script that tokenizes 5 sample sentences (using `tiktoken` if installed, or a BPE-style subword estimator fallback) and reports token counts.
- [output/tokenization_results.txt](./output/tokenization_results.txt) — Verified output from running `tokenizer_demo.py`.
- See [notes.md](./notes.md) for deep-dive notes on autoregressive generation and BPE.

---

## ❓ Doubts

- None for Day 08.

---

## ➡️ Next Day

- **Day 9 (Friday, 11 Dec 2026):** *Vocabulary in LLMs + embeddings — intuition & examples + Context window & context length*.

---

## 🇮🇳 Hinglish Explanation (Easy Samajh)

- **Language Model kya karta hai?** Bilkul ek smart autocomplete ki tarah — pichle saare words dekh kar guess karta hai ki **agla sabse best token** kya aayega.
- **ChatGPT app kaise chalta hai?** LLM ki khud ki koi memory nahi hoti (**stateless**). Jab tum `"Aur batao"` likhte ho, toh ChatGPT ka backend poori purani chat history + naya message ek saath LLM ko bhejta hai, aur model ek-ek token stream karke reply deta hai.
- **Tokens aur Tokenization kya hai?** Model direct English words nahi padhta — woh text ko chhote-chhote pieces (**tokens**) mein todta hai (BPE method se). Jaise `"unbelievable"` ek word hai, par tokenizer usko `["un", "believ", "able"]` jaise 3 tokens mein tod sakta hai.
- **Best Example:** Simple English mein `100 tokens ≈ 75 words`, par agar tum Python code ya emojis `🚀` bhejoge toh symbols ki wajah se **zyada tokens** lagte hain — isliye API bill aur context limit hamesha **tokens** mein count hoti hai!

---

## 🖼️ Visual Badges & Live Flow

![LLM Deep Dive](https://img.shields.io/badge/Section_2-LLM_Deep_Dive-8B5CF6?style=for-the-badge)
![Tokenization](https://img.shields.io/badge/Tokenization-BPE_Subwords-0EA5E9?style=for-the-badge)
![Autoregressive](https://img.shields.io/badge/Generation-Next_Token_Prediction-10B981?style=for-the-badge)

```mermaid
flowchart LR
    UI["💬 Chat UI<br/>User sends prompt"] --> API["⚙️ Backend API<br/>Attaches system + chat history"]
    API --> TOK["✂️ Tokenizer (BPE)<br/>Text → Token IDs [15496, 995]"]
    TOK --> LLM["🧠 LLM Forward Pass<br/>Predicts next token probabilities"]
    LLM --> LOOP{"Stop Token<br/>Reached?"}
    LOOP -- "No (append token)" --> LLM
    LOOP -- "Yes (detokenize)" --> REPLY["📩 Stream Reply to UI"]
```

### 🖼️ How It Works (Visual Diagram)

![Day 08 Visual Diagram](./output/day08_visual.png)

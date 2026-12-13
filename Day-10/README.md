# Day 10 — Transformer Architecture (High-Level Overview)

| Field | Details |
| :--- | :--- |
| **Date** | Saturday, 12 Dec 2026 |
| **Topic** | Transformer architecture — high-level overview |
| **Section** | 2. LLM Deep Dive |
| **Status** | ✅ Done |
| **Daily Rule** | 90 mins (`30m` Learn + `45m` Build + `15m` Notes) |

---

## 📖 What I Studied

- **The Transformer Revolution (2017):** Introduced in *"Attention Is All You Need"* (Vaswani et al.), replacing slow sequential RNNs/LSTMs with **parallelizable self-attention**.
- **Core Building Blocks:** Token Embeddings + Positional Encoding, Multi-Head Self-Attention, Residual Connections (`Add & Norm`), Feed-Forward Neural Network (FFN/MLP), and the final Linear + Softmax prediction head.
- **Three Transformer Families:** **Encoder-Only** (understanding/classification), **Decoder-Only** (modern generative LLMs), and **Encoder-Decoder** (translation/seq2seq).

---

## 🛠️ What I Built — Encoder / Decoder Block Diagram & Variants

### 1. High-Level Encoder–Decoder Block Diagram

```text
   INPUT TOKENS                                      OUTPUT TOKENS (shifted right)
        │                                                         │
        ▼                                                         ▼
[Input Embedding + Pos Encoding]                  [Output Embedding + Pos Encoding]
        │                                                         │
        ▼                                                         ▼
┌───────────────────────────────┐                 ┌───────────────────────────────┐
│       ENCODER BLOCK (×N)      │                 │       DECODER BLOCK (×N)      │
│  1. Multi-Head Self-Attention │                 │  1. Masked Multi-Head Attn    │
│  2. Add & LayerNorm           │                 │  2. Add & LayerNorm           │
│  3. Feed-Forward Network (FFN)├──── K, V ──────►│  3. Cross-Attention (Q+K,V)   │
│  4. Add & LayerNorm           │                 │  4. Add & LayerNorm           │
└───────────────────────────────┘                 │  5. Feed-Forward Network      │
                                                  │  6. Add & LayerNorm           │
                                                  └───────────────┬───────────────┘
                                                                  ▼
                                                       [Linear + Softmax]
                                                                  │
                                                                  ▼
                                                       Next-Token Probabilities
```

### 2. Transformer Variants Compared

| Architecture | Examples | Attention Type | Best For |
| :--- | :--- | :--- | :--- |
| **Encoder-Only** | BERT, RoBERTa | Bidirectional (sees left + right context) | Embeddings, classification, NER, semantic search |
| **Decoder-Only** | GPT, Claude, Gemini, Llama | Causal / Masked (sees only past tokens) | Text generation, chat, coding, reasoning, agents |
| **Encoder–Decoder** | Original Transformer, T5, BART | Bidirectional Encoder + Causal/Cross Decoder | Machine translation, structured seq2seq |

---

## 🔑 Key Points

1. **Parallel Processing:** Unlike RNNs that read one word at a time, Transformers process all input tokens in parallel during training.
2. **Positional Encoding:** Because self-attention has no built-in word order, positional info (`sin/cos`, `RoPE`) is added so `"dog bites man"` ≠ `"man bites dog"`.
3. **Residual Connections (`Add & Norm`):** Skip connections prevent vanishing gradients and keep deep 32–96+ layer Transformers trainable.
4. **Decoder-Only Dominates LLMs:** Modern LLMs (`GPT`, `Claude`, `Gemini`, `Llama`) use stacked **Decoder-Only** blocks with causal masking for next-token prediction.

---

## 💻 Code / Output

- [code/transformer_block_sim.py](./code/transformer_block_sim.py) — Python script tracing tensor shapes and data flow through a Transformer block (`Embedding + PosEnc → Self-Attention → Add & Norm → FFN → Logits`).
- [output/transformer_trace.txt](./output/transformer_trace.txt) — Verified execution trace from running `transformer_block_sim.py`.
- See [notes.md](./notes.md) for block-by-block breakdown and architecture notes.

---

## ❓ Doubts

- None for Day 10. (Will dive deeper into Q, K, V attention math intuition on Day 11.)

---

## ➡️ Next Day

- **Day 11 (Sunday, 13 Dec 2026):** *Attention mechanism — intuition* — Explain attention in plain words, with an example.

---

## 🇮🇳 Hinglish Explanation (Easy Samajh)

- **Transformer kya hai?** 2017 ka woh magic architecture jisne poora GenAI boom shuru kiya! Pehle ke RNN models ek-ek word karke slow padhte the, par Transformer **poora sentence ek saath** parallel mein process karta hai.
- **Encoder vs Decoder simple farq:**
  - **Encoder (Samajhne wala):** Poore sentence ko aage-peeche dono taraf se dekh kar meaning nikalta hai (jaise **BERT** — search aur classification ke liye best).
  - **Decoder (Likhne wala):** Sirf pichle words dekh kar agla word predict karta hai (jaise **GPT, Claude, Gemini, Llama** — chat aur code generation ke liye best).
  - **Encoder + Decoder:** Ek padhta hai, dusra translate/generate karta hai (jaise Google Translate / T5).
- **Best Example:** Socho ek team mein **Attention** sab words ke beech connection dhoondhta hai (*"bank"* ka matlab river bank hai ya money bank?), aur **Feed-Forward Network (FFN)** har word ki samajh ko aur polish karke agle layer ko deta hai — aise 32 se 96+ layers upar jaate hain aur end mein `Softmax` agla best word choose karta hai!

---

## 🖼️ Visual Badges & Live Flow

![Transformer](https://img.shields.io/badge/Architecture-Transformer_2017-8B5CF6?style=for-the-badge)
![DecoderOnly](https://img.shields.io/badge/Modern_LLMs-Decoder_Only-0EA5E9?style=for-the-badge)
![Attention](https://img.shields.io/badge/Core-Self_Attention_%2B_FFN-10B981?style=for-the-badge)

```mermaid
flowchart TD
    IN["📝 Input Tokens"] --> EMB["🧭 Input Embedding + Positional Encoding"]
    EMB --> ENC_ATT["👁️ Encoder: Multi-Head Self-Attention"]
    ENC_ATT --> ENC_NORM["➕ Add & LayerNorm"]
    ENC_NORM --> ENC_FFN["⚙️ Feed-Forward Network (FFN)"]
    ENC_FFN --> ENC_OUT["📦 Encoder Memory (K, V)"]

    OUT_IN["📝 Output Tokens (Shifted)"] --> DEC_EMB["🧭 Output Embedding + Pos Encoding"]
    DEC_EMB --> DEC_MASK["🎭 Decoder: Masked Self-Attention"]
    DEC_MASK --> DEC_CROSS["🔗 Cross-Attention (Q from Decoder + K,V from Encoder)"]
    ENC_OUT --> DEC_CROSS
    DEC_CROSS --> DEC_FFN["⚙️ Feed-Forward Network (FFN)"]
    DEC_FFN --> HEAD["🎯 Linear + Softmax → Next Token"]
```

### 🖼️ How It Works (Visual Diagram)

![Day 10 Visual Diagram](./output/day10_visual.png)

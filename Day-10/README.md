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

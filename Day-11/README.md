# Day 11 — Attention Mechanism (Intuition)

| Field | Details |
| :--- | :--- |
| **Date** | Sunday, 13 Dec 2026 |
| **Topic** | Attention mechanism — intuition |
| **Section** | 2. LLM Deep Dive |
| **Status** | ✅ Done |
| **Daily Rule** | 90 mins (`30m` Learn + `45m` Build + `15m` Notes) |

---

## 📖 What I Studied

- **Why Attention Exists:** Words change meaning depending on context (e.g., *"apple"* the fruit vs. *"Apple"* the company, or *"bank"* of a river vs. *"bank"* account). Attention lets every token dynamically look at the other relevant tokens in the sentence.
- **Query, Key, Value (Q, K, V) Intuition:** Think of searching a library — **Query** is what you are looking for, **Key** is the label on each book, and **Value** is the actual content inside the book.
- **Multi-Head & Causal Attention:** Multiple heads let the model track grammar, pronouns, and long-range dependencies in parallel; **causal masking** prevents future tokens from leaking during generation.

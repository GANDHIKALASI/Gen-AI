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

---

## 🛠️ What I Built — Plain-Words Attention & Example

### 1. Plain-Words Explanation
> **Attention is a relevance spotlight:** When reading a sentence, each word asks *"Which other words in this sentence help explain who or what I refer to?"* — and blends their meaning based on relevance scores that sum to `100%`.

### 2. Concrete Example: Pronoun Resolution
Sentence: **`"The animal didn't cross the street because it was too tired."`**

When the model processes the word **`"it"`**:
- **Query (`"it"`):** *"Who am I referring to?"*
- **Keys (other words):** `"animal"` (matches living/tired subject), `"street"` (object), `"tired"` (state)
- **Attention Weights (after Softmax):** `"animal"` gets **~62%**, `"tired"` gets **~8%**, `"street"` gets **~5%**, others share the rest.
- **Result:** `"it"` absorbs `"animal"`'s meaning so the model knows the **animal** was tired — not the street!

### 3. Q, K, V Roles at a Glance

| Vector | Analogy (Search / Library) | Role in Self-Attention |
| :--- | :--- | :--- |
| **Query (`Q`)** | What I am searching for | Current token asking for relevant context |
| **Key (`K`)** | Index tag on each book | Every token advertising what info it holds |
| **Value (`V`)** | Content inside the book | Actual semantic info blended into the output |

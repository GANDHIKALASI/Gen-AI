# Day 09 — Vocabulary, Embeddings & Context Window

| Field | Details |
| :--- | :--- |
| **Date** | Friday, 11 Dec 2026 |
| **Topic** | Vocabulary in LLMs + embeddings — intuition & examples + Context window & context length |
| **Section** | 2. LLM Deep Dive |
| **Status** | ✅ Done |
| **Daily Rule** | 90 mins (`30m` Learn + `45m` Build + `15m` Notes) |

---

## 📖 What I Studied

- **Vocabulary in LLMs:** Every LLM has a fixed **vocabulary table** (typically 50,000 to 128,000+ subword tokens). Each token maps to a unique integer **Token ID**.
- **Embeddings (Intuition & Examples):** Token IDs alone have no sense of similarity (`412` isn't "closer" to `413` than `9000`). An **embedding layer** converts each token/text into a dense vector of numbers (e.g., 768 or 1536 dimensions) where **similar meanings sit close together** in vector space.
- **Context Window & Context Length:** The maximum number of tokens (`input + output`) an LLM can "see" at once (e.g., 8K, 128K, 1M–2M). Everything outside the context window is forgotten unless stored externally (like RAG or a database).

---

## 🛠️ What I Built — Nearest Words & Context Overflow Test

### 1. Nearest Words for 5 Sample Words (Cosine Similarity)

| Sample Word | Top 3 Nearest Words (Vector Space) | Why They Cluster Together |
| :--- | :--- | :--- |
| **`king`** | `queen`, `prince`, `monarch` | Royalty & leadership dimensions align |
| **`coffee`** | `espresso`, `tea`, `latte` | Beverage / cafe context similarity |
| **`python`** | `javascript`, `coding`, `fastapi` | Programming & software engineering cluster |
| **`doctor`** | `nurse`, `hospital`, `medicine` | Healthcare & clinical domain proximity |
| **`rocket`** | `spaceship`, `orbit`, `astronaut` | Aerospace & space-flight cluster |

### 2. What Breaks When Context Overflows (`max_context = 128 tokens` simulation)

| Scenario | Total Tokens | Result | What Breaks? |
| :--- | :---: | :--- | :--- |
| **Safe Prompt** | 58 / 128 | ✅ Fits cleanly | System prompt, chat history & reply all fit |
| **Silent Truncation (Sliding Window)** | 150 / 128 | ⚠️ Drops oldest 22 tokens | Model forgets the early **system rules** or **user goal** |
| **Strict API Limit** | 150 / 128 | ❌ `ContextLengthExceeded` | Request fails with HTTP 400 error until trimmed |
| **Overstuffed Long Context** | 126 / 128 | ⚠️ Output cut off at 2 tokens | Reply truncates mid-sentence (`finish_reason = length`) |

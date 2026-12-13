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

---

## 🔑 Key Points

1. **Vocabulary Size Trade-off:** Larger vocabularies represent text in fewer tokens (faster inference) but make the embedding matrix heavier.
2. **Cosine Similarity Measures Meaning:** Two embeddings with cosine similarity near `1.0` share semantic meaning; near `0.0` are unrelated.
3. **Context Window = Input + Output:** You cannot send 128K input tokens to a 128K model and still expect a 4K-token reply — input and output share the same budget.
4. **"Lost in the Middle":** Even inside huge context windows (e.g., 1M tokens), models pay strongest attention to the start and end, and can miss details buried in the middle.

---

## 💻 Code / Output

- [code/embeddings_and_context_demo.py](./code/embeddings_and_context_demo.py) — Zero-dependency Python script computing cosine similarity for 5 sample words and simulating context window overflow failure modes.
- [output/day09_results.txt](./output/day09_results.txt) — Verified output from running `embeddings_and_context_demo.py`.
- See [notes.md](./notes.md) for deep-dive intuition on embeddings, cosine similarity, and context budgets.

---

## ❓ Doubts

- None for Day 09.

---

## ➡️ Next Day

- **Day 10 (Saturday, 12 Dec 2026):** *Transformer architecture — high-level overview* — Draw the encoder/decoder block diagram.

---

## 🇮🇳 Hinglish Explanation (Easy Samajh)

- **Vocabulary kya hai?** LLM ki ek giant dictionary (50K–128K+ tokens) jisme har token ka ek fixed number (Token ID) hota hai.
- **Embeddings kya hote hain?** Token ID sirf ek roll number hai — usse meaning nahi pata chalta. **Embedding** har word/sentence ko ek numbers ki list (vector) mein badal deta hai taaki **similar meaning wale words ek dusre ke paas** aayein!
  - *Example:* `"king"` ke sabse paas `"queen"`, `"prince"`, `"monarch"` honge — `"coffee"` ya `"rocket"` door honge!
- **Context Window kya hai?** Yeh LLM ki **working memory** (desk size) hai. Agar model ka context window `128K` tokens hai, toh `input + output` milakar `128K` ke andar hi rehna padega.
- **Overflow hone par kya toot-ta hai?** Ya toh API error (`ContextLengthExceeded`) de deti hai, ya purane messages silently cut ho jaate hain aur model **shuru ke system instructions bhool jaata hai**!

---

## 🖼️ Visual Badges & Live Flow

![Vocabulary](https://img.shields.io/badge/LLM_Vocab-50K_to_128K_Tokens-6366F1?style=for-the-badge)
![Embeddings](https://img.shields.io/badge/Embeddings-Cosine_Similarity-0EA5E9?style=for-the-badge)
![Context Window](https://img.shields.io/badge/Context_Window-Input_%2B_Output-10B981?style=for-the-badge)

```mermaid
flowchart LR
    T["📝 Token: 'king'"] --> V["📖 Vocab Lookup<br/>Token ID: 11264"]
    V --> E["🧭 Embedding Vector<br/>[0.92, 0.85, 0.12, ...]"]
    E --> SIM["🔍 Nearest Neighbors<br/>queen (0.98), prince (0.96)"]
    E --> CW{"📏 Context Window Check<br/>(Input + Output ≤ Limit?)"}
    CW -- "Yes" --> OK["✅ Full Context Preserved"]
    CW -- "No (Overflow)" --> ERR["❌ Error or Silent Truncation<br/>(System Rules Forgotten!)"]
```

### 🖼️ How It Works (Visual Diagram)

![Day 09 Visual Diagram](./output/day09_visual.png)

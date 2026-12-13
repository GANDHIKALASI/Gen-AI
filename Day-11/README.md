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

---

## 🔑 Key Points

1. **Dynamic Context Mixing:** Static embeddings give `"bank"` one fixed vector; Self-Attention updates it using surrounding words (`"river"` vs `"money"`).
2. **Scaled Dot-Product:** Dividing `Q · Kᵀ` by $\sqrt{d_k}$ keeps gradients stable before `Softmax` turns scores into percentages.
3. **Multi-Head = Multiple Perspectives:** One head tracks pronouns (`it → animal`), another tracks verb-object (`cross → street`), another tracks negation (`didn't`).
4. **Why $O(N^2)$ Cost:** Every token compares its Query against every token's Key — doubling context length quadruples attention pairs.

---

## 💻 Code / Output

- [code/attention_intuition.py](./code/attention_intuition.py) — Zero-dependency Python script computing scaled dot-product attention (`Q · Kᵀ / √d → Softmax → Weighted V`) on a concrete pronoun example.
- [output/attention_weights.txt](./output/attention_weights.txt) — Verified attention weight distribution from running `attention_intuition.py`.
- [output/day11_visual.png](./output/day11_visual.png) — Attention heatmap + Q-K-V visual diagram.
- See [notes.md](./notes.md) for Q/K/V and Multi-Head Attention intuition.

---

## ❓ Doubts

- None for Day 11.

---

## ➡️ Next Day

- **Day 12 (Monday, 14 Dec 2026):** *Model parameters, weights & biases* — Explain params vs weights with a tiny example.

---

## 🇮🇳 Hinglish Explanation (Easy Samajh)

- **Attention Mechanism kya hai?** Simple words mein, **attention ek focus spotlight hai** — jab model ek sentence padhta hai, toh har word dekhta hai ki *"is sentence ke baaki words mein mere liye sabse zaroori kaunsa word hai?"*
- **Best Example:** Sentence dekho: `"The animal didn't cross the street because it was too tired."`
  - Yahan `"it"` ka matlab kya hai — `animal` ya `street`?
  - Self-Attention `"it"` ka **Query** baaki sab words ke **Key** se match karta hai → `"animal"` pe sabse zyada score (**62%**) aata hai → model samajh jaata hai ki **animal thaka hua tha, street nahi**!
- **Q, K, V ka desi example (YouTube Search):**
  - **Query (`Q`):** Jo tum search bar mein likhte ho (*"python tutorial"*).
  - **Key (`K`):** Video ka title & tags.
  - **Value (`V`):** Video ke andar ka actual content jo tumhe milta hai!

---

## 🖼️ Visual Badges, Image & Live Flow

![Attention](https://img.shields.io/badge/Core-Self_Attention-38BDF8?style=for-the-badge)
![QKV](https://img.shields.io/badge/Mechanism-Query_Key_Value-F59E0B?style=for-the-badge)
![MultiHead](https://img.shields.io/badge/Scale-Multi_Head_Attention-10B981?style=for-the-badge)

![Day 11 Attention Mechanism Visualization](./output/day11_visual.png)

```mermaid
flowchart LR
    T["📝 Token: 'it'"] --> Q["🔎 Query (Q)<br/>What do I refer to?"]
    ALL["📚 All Tokens<br/>('animal', 'street', 'tired')"] --> K["🏷️ Keys (K)<br/>What each token represents"]
    ALL --> V["📦 Values (V)<br/>Meaning of each token"]
    Q --> DOT["⚡ Score = (Q · Kᵀ) / √d"]
    K --> DOT
    DOT --> SM["📊 Softmax (%)<br/>animal: 62%, street: 5%"]
    SM --> MIX["🧬 Weighted Sum with V<br/>'it' absorbs 'animal' context"]
    V --> MIX
```

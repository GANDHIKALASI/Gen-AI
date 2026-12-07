# Day 05 — LLM Families: GPT, Claude, Gemini

| Field | Details |
| :--- | :--- |
| **Date** | Monday, 7 Dec 2026 |
| **Topic** | LLM families: GPT, Claude, Gemini |
| **Section** | 1. Intro to GenAI |
| **Status** | ✅ Done |
| **Daily Rule** | 90 mins (`30m` Learn + `45m` Build + `15m` Notes) |

---

## 📖 What I Studied

- **The Big Three Proprietary LLM Families:** Explored how **OpenAI (GPT)**, **Anthropic (Claude)**, and **Google (Gemini)** position their model tiers (flagship vs. fast/mini vs. reasoning).
- **Trade-offs in Production:** Compared context window sizes, multimodal capabilities, coding/reasoning strengths, and API pricing tiers (input vs. output token cost).
- **Model Routing:** Learned why production GenAI apps route simple tasks to mini/flash tiers and reserve flagship/reasoning models for complex planning or code generation.

---

## 🛠️ What I Built — GPT vs. Claude vs. Gemini Comparison Table

| Family | Maker | Model Tiers | Context Window | Key Strengths | Pricing Tier (Relative) | Best Use Cases |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **GPT** | OpenAI | Flagship (`GPT-4o`), Fast (`4o-mini`), Reasoning (`o1` / `o3`) | 128K – 200K+ tokens | Strong all-rounder, mature tool calling, structured JSON outputs, broad ecosystem | Medium–High (flagship) / Very Low (`mini`) | General assistants, structured extraction, multi-step reasoning |
| **Claude** | Anthropic | Flagship (`Opus`), Balanced (`Sonnet`), Fast (`Haiku`) | 200K tokens | Top-tier coding, instruction following, nuanced writing, agentic workflows | High (`Opus`), Medium (`Sonnet`), Low (`Haiku`) | Software engineering, code review, long-doc analysis, agents |
| **Gemini** | Google | Flagship (`Pro`), Fast (`Flash`), Lightweight (`Flash-Lite`) | 1M – 2M tokens | Massive native context window, native multimodal (text, image, audio, video), strong price-to-performance | Low–Medium (`Pro`), Very Low (`Flash`) | Video/audio/PDF analysis, huge-repo context, high-volume apps |

---

## 🔑 Key Points

1. **Tiered Model Families:** Every major provider offers a **fast/cheap tier** (Mini / Haiku / Flash), a **balanced workhorse** (4o / Sonnet / Pro), and **deep reasoning** modes.
2. **Context Window vs. Cost:** Gemini leads on ultra-long context (1M–2M tokens), while Claude and GPT excel at precision in coding and structured tool use.
3. **Output Tokens Cost More:** Across all three providers, output (generated) tokens are typically 3×–5× more expensive than input tokens — keeping responses concise directly cuts cost.

---

## 💻 Code / Output

- `code/` — Reserved for code experiments (`.gitkeep`).
- `output/` — Reserved for outputs/artifacts (`.gitkeep`).
- See [notes.md](./notes.md) for model-tier selection notes.

---

## ❓ Doubts

- None for Day 05.

---

## ➡️ Next Day

- **Day 6 (Tuesday, 8 Dec 2026):** *LLM families: Llama, Mistral, Qwen, Phi, Grok* — Note open-weight vs API-only + best use each.

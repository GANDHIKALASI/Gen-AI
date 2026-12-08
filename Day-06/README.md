# Day 06 — LLM Families: Llama, Mistral, Qwen, Phi, Grok

| Field | Details |
| :--- | :--- |
| **Date** | Tuesday, 8 Dec 2026 |
| **Topic** | LLM families: Llama, Mistral, Qwen, Phi, Grok |
| **Section** | 1. Intro to GenAI |
| **Status** | ✅ Done |
| **Daily Rule** | 90 mins (`30m` Learn + `45m` Build + `15m` Notes) |

---

## 📖 What I Studied

- **Open-Weight Ecosystem:** Explored how **Llama (Meta)**, **Mistral**, **Qwen (Alibaba)**, and **Phi (Microsoft)** compete with proprietary models by releasing downloadable weights for self-hosting, fine-tuning, and local inference.
- **API-Only Challenger:** Studied **Grok (xAI)** — an API-first model family known for real-time X/web context, coding/reasoning modes, and fast inference.
- **Small Language Models (SLMs) vs. Large Open Models:** Understood why `Phi` (3.8B–14B) and `Qwen-7B/14B` run on laptops/edge devices while `Llama 70B/405B` and `Qwen-72B` target server-grade GPUs.

---

## 🛠️ What I Built — Open-Weight vs. API-Only Comparison Table

| Family | Maker | Access Type | Popular Sizes / Tiers | Key Strengths | Best Use Case |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Llama** | Meta | **Open-Weight** (Custom community license) | `8B`, `70B`, `405B` (Llama 3.x / 4) | Huge ecosystem, strong English & general reasoning, supported everywhere (Ollama, vLLM, Groq, Bedrock) | Default open-weight choice for private RAG, fine-tuning & self-hosted chatbots |
| **Mistral** | Mistral AI | **Open-Weight + API** (`Mistral Large` API; `7B/8x7B/Small` open) | `7B`, `Mixtral 8x7B/8x22B`, `Small/Large`, `Codestral` | Fast Mixture-of-Experts (MoE) efficiency, strong European/multilingual & code (`Codestral`) | Low-latency EU-compliant apps, fast MoE serving, code completion |
| **Qwen** | Alibaba | **Open-Weight** (Apache 2.0 on most) | `0.5B` to `72B+`, `Qwen-Coder`, `QwQ` | Top-tier math, coding (`Qwen-Coder`), multilingual (EN + Asian languages), permissive Apache 2.0 | Coding assistants, math/reasoning, enterprise self-hosting without license friction |
| **Phi** | Microsoft | **Open-Weight** (MIT license) | `Phi-3 / Phi-4` (`3.8B`–`14B`) | Tiny footprint trained on high-quality synthetic/curated textbook data; punches above its weight | On-device / laptop / mobile / edge AI & ultra-cheap high-speed classification |
| **Grok** | xAI | **API-Only** (Closed weights, except older Grok-1) | `Grok-2 / Grok-3` | Real-time X (Twitter) + web awareness, fast reasoning, fewer refusals on edge queries | Real-time news/social trend analysis & fast API chat workflows |

---

## 🔑 Key Points

1. **Apache 2.0 / MIT vs. Custom Licenses:** `Qwen` (Apache 2.0) and `Phi` (MIT) have minimal commercial restrictions, whereas `Llama` has a custom license (e.g., MAU threshold for giant tech companies).
2. **Mixture-of-Experts (MoE):** `Mixtral` activates only a fraction of its total parameters per token — giving large-model quality at small-model speed.
3. **Small Models Win on Edge:** `Phi` proves that clean, curated training data lets a 3.8B–14B model rival much larger older models on reasoning and coding.
4. **Open-Weight ≠ Only Self-Host:** You can also run `Llama`, `Mistral`, and `Qwen` via fast serverless APIs like **Groq**, **Together AI**, **Fireworks**, or **AWS Bedrock**.

---

## 💻 Code / Output

- [code/llm_selector.py](./code/llm_selector.py) — Python CLI helper to recommend the right LLM family (`Llama`, `Mistral`, `Qwen`, `Phi`, `Grok`) based on privacy, hardware, and task requirements.
- [output/comparison_summary.txt](./output/comparison_summary.txt) — Generated recommendation matrix from running `llm_selector.py`.
- See [notes.md](./notes.md) for deep-dive notes on each family and hosting tools (`Ollama`, `vLLM`).

---

## ❓ Doubts

- None for Day 06.

---

## ➡️ Next Day

- **Day 7 (Wednesday, 9 Dec 2026):** *Google Colab + LLM SDKs; first LLM API call* — Run your first API call in Colab.

---

## 🇮🇳 Hinglish Explanation (Easy Samajh)

- **Open-Weight vs API-Only simple funda:**
  - **Llama (Meta):** Open-weight ka king — bilkul popular default choice. Private company data ke saath apne server pe RAG ya chatbot banana ho toh Llama sabse zyada use hota hai.
  - **Mistral:** Fast aur smart European model — iska `Mixtral` (MoE) architecture kam compute mein fast speed deta hai, aur `Codestral` coding ke liye mast hai.
  - **Qwen (Alibaba):** Coding (`Qwen-Coder`) aur Math mein beast hai, aur Apache 2.0 license ki wajah se commercial projects mein bina tension ke use kar sakte ho.
  - **Phi (Microsoft):** Chhota packet bada dhamaka! Sirf 3.8B–14B size mein bhi laptop ya mobile/edge device pe locally fast chal jaata hai.
  - **Grok (xAI):** API-only model hai — live X (Twitter) trends aur real-time information ke saath fast responses ke liye best hai.
- **Best Example:** Agar tumhe **apne laptop pe bina internet** ek coding helper chalana hai → **Phi** ya **Qwen-Coder 7B** (via Ollama) use karo; agar company ke private cloud pe heavy chatbot chahiye → **Llama 70B**; aur agar live social/news trends analyze karne hain → **Grok API**!

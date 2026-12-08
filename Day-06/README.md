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

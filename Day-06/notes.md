# Day 06 Notes — LLM Families: Llama, Mistral, Qwen, Phi, Grok

## 1. Llama (Meta) — Open-Weight Standard

- **Access:** Open-weight (Llama Community License — free for almost all builders; special terms only for very large platforms >700M MAU).
- **Sizes:** `8B` (runs on consumer GPU/laptop), `70B` (strong server workhorse), `405B` (frontier teacher/distillation model).
- **Why Engineers Love It:** Every inference engine (`vLLM`, `Ollama`, `llama.cpp`, `TGI`), cloud host (`Bedrock`, `Vertex`, `Groq`, `Together`), and fine-tuning tool (`Unsloth`, `Axolotl`) supports Llama on Day 1.
- **Best Use:** General-purpose private RAG, custom LoRA fine-tuning, and on-prem enterprise assistants.

---

## 2. Mistral (Mistral AI) — MoE & European Precision

- **Access:** Hybrid — open-weight models (`Mistral 7B`, `Mixtral 8x7B`, `Mixtral 8x22B`, `Mistral Small`) + commercial API-only flagships (`Mistral Large`).
- **Key Architecture:** **Mixture-of-Experts (MoE)** — e.g., `Mixtral 8x7B` has ~47B total parameters but only activates ~13B per token, giving fast throughput with strong quality.
- **Specialized Variant:** `Codestral` for code generation and fill-in-the-middle autocomplete.
- **Best Use:** Low-latency serving, European language/compliance workloads, and fast code completion.

---

## 3. Qwen (Alibaba) — Coding, Math & Apache 2.0

- **Access:** Open-weight (mostly **Apache 2.0** — super permissive for commercial products).
- **Variants:** `Qwen-0.5B` to `72B+`, `Qwen-Coder` (coding specialist), `QwQ` (reasoning).
- **Best Use:** Local/self-hosted coding assistants, math-heavy workflows, and multilingual apps without licensing headaches.

---

## 4. Phi (Microsoft) — Small Language Models (SLMs)

- **Access:** Open-weight (**MIT License**).
- **Why It Matters:** Instead of brute-forcing trillion-token web scrapes, Phi trains on ultra-clean synthetic/textbook-style data (`3.8B`–`14B` params).
- **Best Use:** Running offline on laptops/phones, edge IoT, and fast low-cost classification/extraction.

---

## 5. Grok (xAI) — API-Only Real-Time Challenger

- **Access:** **API-only** for current versions (`Grok-2`, `Grok-3`; only older Grok-1 weights were released).
- **Key Edge:** Tight integration with live X (Twitter) and web data + fast reasoning modes.
- **Best Use:** Real-time social/news monitoring, trend summarization, and fast API-based chat.

---

## Quick Hosting Cheatsheet (Open-Weight)

- **Laptop / Local Dev:** `Ollama` or `LM Studio` using **GGUF** 4-bit quantized weights (`Q4_K_M`).
- **Production GPU Serving:** `vLLM` or `TGI` with **PagedAttention** and continuous batching.
- **Zero-Ops Serverless Open Models:** `Groq`, `Together AI`, `Fireworks`, `AWS Bedrock`.

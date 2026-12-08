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

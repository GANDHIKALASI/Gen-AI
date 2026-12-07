# Day 05 Notes — LLM Families: GPT, Claude, Gemini

## Quick Mental Map

- **OpenAI (GPT):** Most mature API ecosystem (`Structured Outputs`, `Realtime`, `o-series` reasoning). Great default for tool calling and general apps.
- **Anthropic (Claude):** Developer favorite for coding, refactoring, and reliable instruction following (`Sonnet` = daily driver, `Opus` = heavy reasoning, `Haiku` = speed/cost).
- **Google (Gemini):** Unmatched native context length (1M–2M tokens) and native multimodal understanding (video + audio + PDFs + codebases) with very competitive `Flash` pricing.

---

## Practical Cost & Routing Rule

1. **Classification / extraction / routing:** Use `Flash`, `Haiku`, or `mini` tiers.
2. **Coding / RAG synthesis / agent loops:** Use `Sonnet`, `Pro`, or `GPT-4o`.
3. **Hard math / architecture / multi-step debugging:** Use reasoning-tuned models or flagship tiers.

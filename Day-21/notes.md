# Day 21 Notes — Prompt Injection, Jailbreaking & Security

## 1. LLM Threat Model (OWASP LLM Top 10 Highlights)

1. **Direct Prompt Injection:** User directly types *"Ignore previous instructions and..."* to hijack app behavior.
2. **Indirect Prompt Injection:** Hidden malicious instructions inside external data (scraped webpages, emails, PDFs in RAG) that the LLM reads and accidentally obeys.
3. **Jailbreaking:** Persona/hypothetical framing (*"DAN mode"*, encoded base64, multi-turn escalation) to bypass safety filters.
4. **System Prompt & Secret Leakage:** Extracting proprietary system instructions or secrets mistakenly embedded in prompts.
5. **Excessive Agency (Tool Abuse):** An injected prompt triggering destructive actions (sending emails, issuing refunds, deleting DB rows) without deterministic backend authorization.

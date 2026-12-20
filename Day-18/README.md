# Day 18 — Structured Prompting: XML, JSON & Format Constraints

| Field | Details |
| :--- | :--- |
| **Date** | Sunday, 20 Dec 2026 |
| **Topic** | Structured prompting: XML & JSON, output formatting & format constraints |
| **Section** | 3. Prompt Engineering |
| **Status** | ✅ Done |
| **Daily Rule** | 90 mins (`30m` Learn + `45m` Build + `15m` Notes) |

---

## 📖 What I Studied

- **Structured Prompting with XML Tags:** Using tags like `<instructions>`, `<context>`, `<examples>`, and `<output_format>` cleanly separates rules from raw data so the LLM never confuses them.
- **Forcing JSON Output:** Constraining the model to return machine-readable JSON (via prompt schema + `temperature = 0.0` + provider JSON/Structured Output modes) so backend apps, APIs, and databases can consume replies directly.
- **Format Constraints & Validation:** Why you must always parse and validate LLM JSON in Python (strip ` ```json ` fences, check required keys, types, and allowed enum values) before trusting it downstream.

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

---

## 🛠️ What I Built — XML Prompt & JSON Validation in Code

### 1. XML-Structured Prompt (Input)
```xml
<instructions>
Extract ticket metadata. Return ONLY valid JSON matching the schema. No markdown.
</instructions>
<schema>
{"sentiment": "Positive|Neutral|Negative", "priority": "Low|Medium|High", "category": "billing|bug|feature"}
</schema>
<ticket>App crashed at checkout and charged my card twice!</ticket>
```

### 2. Validation Results Across 3 Simulated LLM Outputs (`json_validator.py`)

| Case | Raw LLM Response | Validator Action | Outcome |
| :---: | :--- | :--- | :--- |
| **1** | Clean JSON `{"sentiment": "Negative", ...}` | `json.loads()` + schema & enum check | ✅ **PASS** |
| **2** | Markdown-fenced `` ```json { ... } ``` `` | Strips ` ```json ` wrapper → parses & validates | ✅ **PASS (Normalized)** |
| **3** | Invalid enum (`"priority": "Urgent"`) / missing key | Catches `ValueError` with exact field reason | ❌ **FAIL → Trigger Retry** |

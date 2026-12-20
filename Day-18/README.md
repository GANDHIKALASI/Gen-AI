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

---

## 🔑 Key Points

1. **XML for Inputs, JSON for Outputs:** XML tags (`<context>`, `<rules>`) are easy for LLMs to parse as input boundaries; JSON is best for structured outputs consumed by code.
2. **Always Strip Markdown Fences:** Even when instructed *"No markdown"*, LLMs often wrap JSON in `` ```json ... ``` `` — handle that defensively in your parser.
3. **Syntax ≠ Schema Validity:** `json.loads()` only proves valid JSON syntax; you still need schema validation (e.g., Pydantic or custom checks) for required keys, types, and enums.
4. **Native Structured Outputs:** Modern APIs (`response_format` / `response_schema`) enforce JSON schemas at decoding time via constrained sampling.

---

## 💻 Code / Output

- [code/json_validator.py](./code/json_validator.py) — Python script building an XML-structured prompt, stripping markdown fences, parsing JSON, and validating required keys/enums across 3 test cases.
- [output/validation_report.txt](./output/validation_report.txt) — Verified validation report from running `json_validator.py`.
- [output/day18_visual.png](./output/day18_visual.png) — Visual pipeline from XML input → JSON output → Python schema validator.
- See [notes.md](./notes.md) for XML vs JSON best practices and retry patterns.

---

## ❓ Doubts

- None for Day 18.

---

## ➡️ Next Day

- **Day 19 (Monday, 21 Dec 2026):** *Prompt templates, dynamic variables + prompt chaining* — Build a reusable template + a 2-step chain.

---

## 🇮🇳 Hinglish Explanation (Easy Samajh)

- **Structured Prompting kya hai?** Jab hum LLM se sirf random English paragraph nahi, balki **exact format** (jaise JSON) mein data chahte hain taaki hamara Python code ya database usko seedha use kar sake.
- **XML aur JSON ka combo:**
  - **XML tags (`<instructions>`, `<ticket>`):** Prompt ke andar alag-alag sections ko saaf separate karne ke liye best hain!
  - **JSON output:** Model se exact keys (`{"sentiment": ..., "priority": ...}`) nikalne ke liye best hai.
- **Code Validation kyun zaroori hai?** Kabhi-kabhi LLM JSON ke upar `` ```json `` laga deta hai ya galat field value bhej deta hai — isliye Python mein `json.loads()` + schema/enum check lagana mandatory hai (fail ho toh auto-retry!).

---

## 🖼️ Visual Badges, Image & Live Flow

![StructuredPrompting](https://img.shields.io/badge/Inputs-XML_Tags-F59E0B?style=for-the-badge)
![JSON](https://img.shields.io/badge/Outputs-Strict_JSON-38BDF8?style=for-the-badge)
![Validation](https://img.shields.io/badge/Code-Schema_Validated-10B981?style=for-the-badge)

![Day 18 Structured Prompting XML and JSON Visualization](./output/day18_visual.png)

```mermaid
flowchart LR
    IN["🏷️ XML-Structured Prompt<br/>&lt;instructions&gt; + &lt;schema&gt; + &lt;ticket&gt;"] --> LLM["🧠 LLM (T=0.0)"]
    LLM --> RAW["📄 Raw Response"]
    RAW --> STRIP["🧹 Strip Markdown Fences"]
    STRIP --> PARSE{"✅ json.loads() +<br/>Schema Valid?"}
    PARSE -- "Yes" --> APP["🚀 Use in App / DB"]
    PARSE -- "No" --> RETRY["🔁 Send Error & Retry"]
```

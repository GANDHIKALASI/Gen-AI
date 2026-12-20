# Day 18 Notes — Structured Prompting: XML & JSON

## 1. XML Tags for Prompt Inputs

- Models (especially Claude, GPT, and Gemini) respond very reliably to semantic XML boundaries:
  - `<instructions>...</instructions>`
  - `<context>...</context>`
  - `<examples>...</examples>`
  - `<output_format>...</output_format>`
- **Why XML over plain Markdown headers?** User text often contains `#` headers or `---` dividers, which can collide with Markdown prompts. XML tags keep boundaries unambiguous.

---

## 2. JSON for Machine-Readable Outputs

- Always give the model an explicit JSON schema (keys + allowed enum values + types).
- Set `temperature = 0.0` for extraction/JSON tasks.
- When available, enable **Structured Outputs / JSON Schema mode** at the API layer (`response_format` / `response_schema`).

---

## 3. Defensive JSON Validation Pipeline in Code

1. **Strip Markdown Fences:** Remove leading `` ```json `` and trailing `` ``` `` if present.
2. **Parse JSON:** Call `json.loads()` inside a `try/except json.JSONDecodeError`.
3. **Validate Schema:** Check required keys, data types, and enum sets (in production, use **Pydantic** `BaseModel.model_validate`).
4. **Retry with Error Feedback:** If validation fails, send the exact error message back to the LLM (max 1–2 retries) so it self-corrects cleanly.

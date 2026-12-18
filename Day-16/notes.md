# Day 16 Notes — Prompt Engineering & Shot Prompting

## 1. How LLMs Interpret Prompts

- LLMs are **pattern-completion engines** trained on billions of documents + instruction pairs.
- Every prompt sets the statistical "direction" for the next tokens.
- If your prompt looks like a generic homework question, the model produces a generic textbook essay.
- If your prompt specifies **who, what, audience, format, and limits**, the model narrows directly to the target distribution.

---

## 2. The 6-Part Prompt Anatomy

1. **Role / Persona:** Who should the model act as? (e.g., *"Senior Backend Engineer"*)
2. **Task:** Clear action verb (*"Classify"*, *"Summarize"*, *"Extract"*, *"Refactor"*).
3. **Context:** Background facts, user level, or retrieved docs.
4. **Examples (Shots):** 0, 1, or 2–5 `(input -> output)` demonstrations.
5. **Constraints:** Word limit, tone, what to avoid, fallback when unsure.
6. **Output Format:** JSON schema, Markdown table, or bullet list.

---

## 3. Zero-Shot vs. One-Shot vs. Few-Shot Trade-Offs

| Technique | When to Use | Watch Out For |
| :--- | :--- | :--- |
| **Zero-Shot** | Simple summarization, translation, clear Q&A on frontier models | Inconsistent formatting across runs |
| **One-Shot** | When you only need to demonstrate the **exact output shape** | Model may over-copy the single example's label or length |
| **Few-Shot (2–5)** | Classification, entity extraction, custom formatting, edge cases | Include balanced/diverse labels so the model doesn't bias toward one class |

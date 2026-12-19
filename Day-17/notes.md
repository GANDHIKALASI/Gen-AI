# Day 17 Notes — Role/Persona Prompting, Message Roles & Context

## 1. Message Roles & Instruction Hierarchy

Modern chat APIs separate a prompt into structured message roles:

1. **`system` (Highest Priority):** Defines *who* the model is, *how* it should respond, and *what rules* it must never break.
2. **`user` (Task + Data):** Carries the user's question and any retrieved context or logs.
3. **`assistant` (History / Examples):** Holds previous replies (for multi-turn memory) or synthetic few-shot examples.

> **Why Separate `system` from `user`?** Keeping rules in `system` and untrusted text in `user` makes prompt injection harder and keeps behavior consistent across turns.

---

## 2. Instruction Prompting + Context Grounding Checklist

1. **Be Specific with Persona:** *"Senior Cloud FinOps Engineer"* works much better than *"helpful assistant"*.
2. **Fence Context Clearly:** Wrap context in `<context>...</context>` or Markdown blocks so the model separates **instructions** from **data**.
3. **Add a Grounding Rule:** *"Answer using ONLY the provided context. If missing, say 'Insufficient data'."*
4. **Measure Before/After:** Compare `specificity`, `groundedness`, and `actionability` when adding context so you know the prompt actually improved.

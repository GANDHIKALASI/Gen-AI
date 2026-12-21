# Day 19 Notes — Prompt Templates & Prompt Chaining

## 1. Designing Safe Reusable Prompt Templates

- **Why Templates?** Hardcoding f-strings inline makes prompts messy, hard to version, and easy to break when a variable is missing.
- **Best Practices:**
  1. Keep templates declarative (`TEMPLATE = "..."` or stored in `.txt`/`.yaml` files).
  2. Validate required `{variables}` before calling the LLM API.
  3. Wrap dynamic user variables in XML tags (`<ticket>{ticket_text}</ticket>`) so user text cannot hijack instructions.
  4. Avoid `str.format()` crashes when JSON examples inside the prompt contain `{}` — either escape braces (`{{ }}`) or use `string.Template` / regex replacement.

---

## 2. Prompt Chaining Patterns

| Pattern | How It Works | Example |
| :--- | :--- | :--- |
| **Sequential Chain** | Step 1 output → Step 2 input | Extract bug JSON → Draft customer email |
| **Router / Branching** | Step 1 classifies intent → routes to specialized prompt | `billing` → Billing Prompt, `bug` → Engineering Prompt |
| **Draft → Critique → Refine** | Step 1 writes draft → Step 2 reviews against checklist → Step 3 fixes | Blog / code / SQL quality gate |

### Trade-Offs
- **Pros:** Higher accuracy per step, easy unit-testing of intermediate JSON, model routing per step.
- **Cons:** Higher total latency and slightly more input tokens across steps.

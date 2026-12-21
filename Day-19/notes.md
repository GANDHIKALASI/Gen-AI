# Day 19 Notes — Prompt Templates & Prompt Chaining

## 1. Designing Safe Reusable Prompt Templates

- **Why Templates?** Hardcoding f-strings inline makes prompts messy, hard to version, and easy to break when a variable is missing.
- **Best Practices:**
  1. Keep templates declarative (`TEMPLATE = "..."` or stored in `.txt`/`.yaml` files).
  2. Validate required `{variables}` before calling the LLM API.
  3. Wrap dynamic user variables in XML tags (`<ticket>{ticket_text}</ticket>`) so user text cannot hijack instructions.
  4. Avoid `str.format()` crashes when JSON examples inside the prompt contain `{}` — either escape braces (`{{ }}`) or use `string.Template` / regex replacement.

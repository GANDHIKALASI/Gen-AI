# Day 27 — Request & Response Models with Pydantic

| Field | Details |
| :--- | :--- |
| **Date** | Tuesday, 29 Dec 2026 |
| **Topic** | Request & response models with Pydantic |
| **Section** | 4. Python, FastAPI & Streamlit |
| **Status** | ✅ Done |
| **Daily Rule** | 90 mins (`30m` Learn + `45m` Build + `15m` Notes) |

---

## 📖 What I Studied

- **Pydantic `BaseModel`:** Runtime data validation and serialization library used under the hood by FastAPI, OpenAI Structured Outputs, LangChain, and MCP.
- **`Field(...)` Constraints & `Literal`:** Enforcing `min_length`, `max_length`, numeric bounds (`ge`, `le`), and strict model allow-lists (`Literal["gemini-2.5-flash", "claude-sonnet", "gpt-4o-mini"]`).
- **Custom Validators (`@field_validator`):** Trimming whitespace and rejecting blank/whitespace-only prompts before they reach your LLM logic.
- **`response_model` Filtering:** Separating `ChatRequest` from `ChatResponse` so internal debug fields or secrets are automatically stripped from API responses.

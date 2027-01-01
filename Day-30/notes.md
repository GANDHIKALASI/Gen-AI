# 📝 Day 30 Notes — Error Handling & HTTP Status Codes

## 1. HTTP Status Code Cheatsheet for GenAI APIs

| Code | Name | Meaning in a GenAI Backend | Should Client Retry? |
| :---: | :--- | :--- | :---: |
| **200** | `OK` | Prompt completed or resource fetched | — |
| **201** | `Created` | New prompt template / conversation saved | — |
| **400** | `Bad Request` | Business-logic error (e.g., blank prompt after trim) | ❌ Fix input |
| **401** | `Unauthorized` | Missing or invalid `X-API-Key` / Bearer token | ❌ Fix auth |
| **404** | `Not Found` | Requested model or template ID does not exist | ❌ Fix ID |
| **422** | `Unprocessable Entity` | FastAPI/Pydantic schema validation failed | ❌ Fix payload |
| **429** | `Too Many Requests` | Rate limit or token quota exceeded | ✅ After `Retry-After` |
| **500** | `Internal Server Error` | Unhandled server exception (mask traceback!) | ⚠️ Maybe |
| **502** | `Bad Gateway` | Upstream LLM provider (OpenAI/Gemini) failed | ✅ With backoff |
| **504** | `Gateway Timeout` | Upstream LLM call exceeded timeout budget | ✅ With backoff |

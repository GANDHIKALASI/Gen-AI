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

---

## 2. `HTTPException` vs. Custom `@app.exception_handler`

### Quick Route Errors: `HTTPException`
```python
from fastapi import HTTPException, status

raise HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail="Model 'gpt-99' is not registered.",
)
```

### Production Pattern: Custom Domain Exceptions + Global Handler
```python
class GenAIAPIError(Exception):
    def __init__(self, error_code: str, message: str, status_code: int, headers: dict | None = None):
        self.error_code = error_code
        self.message = message
        self.status_code = status_code
        self.headers = headers or {}

@app.exception_handler(GenAIAPIError)
async def genai_error_handler(request: Request, exc: GenAIAPIError):
    return JSONResponse(
        status_code=exc.status_code,
        headers=exc.headers,
        content={"error_code": exc.error_code, "message": exc.message, "status": exc.status_code},
    )
```

### Golden Rule for Error Responses
- **Clients** receive a stable `error_code`, human-readable `message`, and `status`.
- **Logs** record full stack traces and `request_id` internally—never leak secrets or tracebacks to callers.

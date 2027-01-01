# 📅 Day 30 — Error handling & HTTP status codes

| Field | Details |
| :--- | :--- |
| **Date** | Friday, 01 Jan 2027 |
| **Topic** | Error handling & HTTP status codes |
| **Section** | 4. Python, FastAPI & Streamlit |
| **Status** | ✅ Done |
| **Daily Rule** | 30m Learn + 45m Build + 15m Notes |

---

## 📖 What I Studied

- **HTTP Status Code Families in FastAPI:**
  - **`2xx` (Success):** `200 OK` for normal responses, `201 Created` when creating a new resource (e.g., saving a prompt template).
  - **`4xx` (Client Errors):** `400 Bad Request` (business-rule error), `401 Unauthorized` (missing/invalid API token), `404 Not Found` (unknown model or prompt ID), `422 Unprocessable Entity` (FastAPI/Pydantic schema validation failure), `429 Too Many Requests` (rate limit exceeded).
  - **`5xx` (Server & Upstream LLM Errors):** `500 Internal Server Error` (unexpected bug — mask traceback!), `502 Bad Gateway` (upstream LLM API returned an error), `504 Gateway Timeout` (LLM inference timed out).
- **`HTTPException` vs. Custom Exception Handlers:**
  - `raise HTTPException(status_code=..., detail=...)` is great for quick route-level errors.
  - Custom domain exceptions (e.g., `RateLimitExceededError`, `UpstreamLLMError`) paired with `@app.exception_handler(...)` enforce a **consistent JSON error envelope** across every endpoint.
- **Security & Observability:**
  - Never expose raw Python tracebacks, internal file paths, or API keys in error responses — return a clean `error_code` + `message` to clients and log full context internally.

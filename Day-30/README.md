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

---

## 🛠️ What I Built

Built a GenAI FastAPI service (`Day-30/code/app.py`) backed by custom domain exceptions (`Day-30/code/errors.py`) and global `@app.exception_handler` hooks that return standardized JSON error envelopes and semantic HTTP status codes.

### Endpoints & Status Code Matrix

| Scenario | Route / Trigger | HTTP Status | Error Code / Response |
| :--- | :--- | :---: | :--- |
| **Valid completion** | `POST /generate` (`gpt-4o-mini`) | `200 OK` | Returns generated JSON reply |
| **Save prompt template** | `POST /templates` (new name) | `201 Created` | Returns created template metadata |
| **Empty/whitespace prompt** | `POST /generate` (`"   "`) | `400 Bad Request` | `INVALID_PROMPT` |
| **Invalid API token** | `X-API-Key: wrong-token` | `401 Unauthorized` | `UNAUTHORIZED_CLIENT` |
| **Unknown model** | `POST /generate` (`model="unknown"`) | `404 Not Found` | `MODEL_NOT_FOUND` |
| **Rate limit exceeded** | `POST /generate` (`simulate="rate_limit"`) | `429 Too Many Requests` | `RATE_LIMIT_EXCEEDED` (+ `Retry-After`) |
| **Upstream LLM failure** | `POST /generate` (`simulate="upstream_error"`) | `502 Bad Gateway` | `UPSTREAM_LLM_ERROR` |
| **Upstream LLM timeout** | `POST /generate` (`simulate="timeout"`) | `504 Gateway Timeout` | `LLM_TIMEOUT` |

---

## 💡 Key Points

- Use FastAPI's `status.HTTP_*` constants (`status.HTTP_201_CREATED`, `status.HTTP_429_TOO_MANY_REQUESTS`, `status.HTTP_502_BAD_GATEWAY`) instead of magic integers for readability.
- Centralize error formatting with `@app.exception_handler(GenAIAPIError)` so every error returns the same predictable schema (`error_code`, `message`, `status_code`, `request_id`).
- Distinguish **client errors (`4xx`)** (caller must fix input/auth/backoff) from **server/upstream errors (`5xx`)** (caller can safely retry with exponential backoff).
- Always attach `Retry-After` headers on `429` responses so client SDKs and frontends know when to retry.

---

## 📂 Code / Output

- **Notes:** [notes.md](./notes.md)
- **Custom Exceptions & Error Envelope:** [code/errors.py](./code/errors.py)
- **FastAPI App with Error Handlers:** [code/app.py](./code/app.py)
- **Verification Script:** [code/test_error_handling.py](./code/test_error_handling.py)
- **Verified Output Log:** [output/error_handling_output.txt](./output/error_handling_output.txt)
- **Visual Diagram:** [output/day30_visual.png](./output/day30_visual.png)

---

## ❓ Doubts / Open Questions

- Should transient `502` / `504` / `429` upstream LLM errors be retried inside the FastAPI backend (with `tenacity`) or surfaced directly to the client for SSE streaming endpoints?

---

## ➡️ Next Day

- **Day 31 (Sat, 02 Jan 2027):** Introduction to Streamlit + project setup; components (text, buttons, inputs, select).

---

## 🇮🇳 Hinglish Explanation

HTTP status codes ko ek **restaurant waiter** ki tarah samjho:
- **`2xx` (200 / 201):** *"Sir, aapka order ready hai!"* — sab kuch sahi chala.
- **`4xx` (400 / 401 / 404 / 429):** Galti **customer (client)** ki side se hai — *"Menu mein ye dish nahi hai (404)"*, *"VIP pass galat hai (401)"*, ya *"Itni jaldi-jaldi order mat bhejo, 15 second ruko (429)"*.
- **`5xx` (500 / 502 / 504):** Galti **kitchen (server / LLM provider)** ki side se hai — *"Kitchen mein gas khatam ho gayi (502)"* ya *"Dish banne mein bahut time lag raha hai (504)"*.

FastAPI mein `@app.exception_handler` lagane ka matlab hai har error par waiter ek **clean, polite JSON slip** dega — na ki kitchen ke andar ki poori traceback client ke saamne phenk dega!

---

## 📊 Visual Summary & Live Flow

![Day 30](https://img.shields.io/badge/Day-30-0ea5e9?style=for-the-badge)
![Topic](https://img.shields.io/badge/Topic-Error_Handling_&_HTTP-10b981?style=for-the-badge)
![FastAPI](https://img.shields.io/badge/FastAPI-Exception_Handlers-f59e0b?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Done-22c55e?style=for-the-badge)

![Day 30 Error Handling & HTTP Status Codes](./output/day30_visual.png)

```mermaid
flowchart LR
    R["Client Request"] --> A{"Auth & Input Valid?"}
    A -- "Bad Key" --> E401["401 Unauthorized"]
    A -- "Bad Input" --> E400["400 / 422 Validation Error"]
    A -- "Valid" --> L{"Call LLM Provider"}
    L -- "OK" --> S200["200 OK / 201 Created"]
    L -- "Rate Limit" --> E429["429 + Retry-After"]
    L -- "Provider Down" --> E502["502 Bad Gateway"]
    L -- "Slow Timeout" --> E504["504 Gateway Timeout"]
    E401 --> H["@app.exception_handler -> Clean JSON Envelope"]
    E400 --> H
    E429 --> H
    E502 --> H
    E504 --> H
```

# Day 25 Notes — Introduction to FastAPI & REST APIs

## 1. REST API Fundamentals

- **Client ↔ Server over HTTP:**
  - `GET` → Read/fetch data or health status (no request body).
  - `POST` → Send JSON payload (e.g., user prompt) to create/compute a result.
  - `PUT` / `PATCH` → Update an existing resource.
  - `DELETE` → Remove a resource.
- **Stateless Requests:** Every HTTP call carries all info needed (headers, auth, JSON body).

---

## 2. Why Uvicorn + ASGI?

- **WSGI (older Flask/Django):** Handles one blocking request per worker thread.
- **ASGI (FastAPI + Uvicorn):** Runs an `asyncio` event loop so one worker can handle hundreds of concurrent `await llm_call()` requests simultaneously.

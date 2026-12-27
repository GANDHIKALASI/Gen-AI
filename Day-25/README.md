# Day 25 — Introduction to FastAPI & Building REST APIs

| Field | Details |
| :--- | :--- |
| **Date** | Sunday, 27 Dec 2026 |
| **Topic** | Introduction to FastAPI + building REST APIs |
| **Section** | 4. Python, FastAPI & Streamlit |
| **Status** | ✅ Done |
| **Daily Rule** | 90 mins (`30m` Learn + `45m` Build + `15m` Notes) |

---

## 📖 What I Studied

- **What a REST API Is:** A clean HTTP interface (`GET`, `POST`, `PUT`, `DELETE`) using JSON payloads so any frontend (Streamlit, React, mobile) can talk to your Python GenAI backend.
- **Why FastAPI for GenAI:** Built on Python type hints + **ASGI (Uvicorn)** for native `async/await` concurrency, automatic request validation, and instant interactive docs at `/docs` (Swagger UI).
- **2-Route Service Pattern:** Every production AI microservice starts with a `GET /health` liveness check and a `POST /ask` (or `/chat`) inference endpoint.

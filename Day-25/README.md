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

---

## 🛠️ What I Built — 2-Route FastAPI App (`GET /health`, `POST /ask`)

### Endpoint Specification (`code/app.py`)

| Method & Route | Purpose | Request Body | Sample JSON Response |
| :--- | :--- | :--- | :--- |
| **`GET /health`** | Server liveness / readiness check | None | `{"status": "ok", "service": "genai-api"}` |
| **`POST /ask`** | Accepts a user prompt and returns LLM reply | `{"prompt": "Explain FastAPI", "model": "gemini-2.5-flash"}` | `{"model": "gemini-2.5-flash", "answer": "...", "tokens_est": 24}` |

### Run Locally
```bash
uvicorn Day-25.code.app:app --reload
# Open http://127.0.0.1:8000/docs for interactive Swagger UI
```

---

## 🔑 Key Points

1. **ASGI + Uvicorn = High Concurrency:** Unlike older WSGI servers (Flask sync), FastAPI runs on ASGI so `async def` routes handle many concurrent LLM calls smoothly.
2. **Automatic `/docs` (Swagger UI):** Every route, parameter, and JSON model automatically generates live browser-testable documentation.
3. **`GET` vs `POST`:** Use `GET` for reading status/data (`GET /health`); use `POST` when sending a JSON payload like a prompt (`POST /ask`).
4. **Always Include `/health`:** Cloud load balancers, Docker, and Kubernetes rely on `GET /health` to verify your AI API is alive.

---

## 💻 Code / Output

- [code/app.py](./code/app.py) — Production-style 2-route FastAPI app (`GET /health`, `POST /ask`).
- [code/test_routes_dryrun.py](./code/test_routes_dryrun.py) — Route verification test script (uses `TestClient` if FastAPI is installed, or direct handler verification).
- [output/api_test_output.txt](./output/api_test_output.txt) — Verified test output for both routes.
- [output/day25_visual.png](./output/day25_visual.png) — Visual architecture of FastAPI + Uvicorn + `/docs`.
- See [notes.md](./notes.md) for REST API and FastAPI fundamentals.

---

## ❓ Doubts

- None for Day 25.

---

## ➡️ Next Day

- **Day 26 (Monday, 28 Dec 2026):** *Request, path & query parameters*.

---

## 🇮🇳 Hinglish Explanation (Easy Samajh)

- **FastAPI kya hai?** Python ka sabse fast aur modern web framework jo tumhare GenAI code ko ek **REST API** mein badal deta hai!
- **REST API ka simple matlab:** Tumhara Python AI code ek server pe chalta hai, aur frontend (Streamlit, React, ya mobile app) HTTP ke through JSON bhej kar answer le sakta hai.
- **2 Routes jo har AI service mein hote hain:**
  1. **`GET /health`:** Check karne ke liye ki server zinda aur ready hai ya nahi (`{"status": "ok"}`).
  2. **`POST /ask`:** User apna prompt JSON mein bhejta hai aur backend LLM se answer nikal ke JSON wapas bhejta hai.
- **Bonus Magic:** `uvicorn` se server chalao aur browser mein `/docs` kholo — **automatic Swagger UI** free mein mil jaata hai test karne ke liye!

---

## 🖼️ Visual Badges, Image & Live Flow

![FastAPI](https://img.shields.io/badge/Backend-FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![REST](https://img.shields.io/badge/API-REST_JSON-38BDF8?style=for-the-badge)
![Swagger](https://img.shields.io/badge/Docs-Swagger_UI_%2Fdocs-85EA2D?style=for-the-badge&logo=swagger&logoColor=black)

![Day 25 FastAPI and REST APIs Visualization](./output/day25_visual.png)

```mermaid
flowchart LR
    CL["🌐 Client / curl / /docs"] --> UV["⚡ Uvicorn ASGI Server"]
    UV --> RT{"🔀 FastAPI Router"}
    RT -- "GET /health" --> H["💚 200 OK: {status: ok}"]
    RT -- "POST /ask (JSON)" --> LLM["🧠 LLM Handler"]
    LLM --> RES["📩 200 OK: {model, answer, tokens_est}"]
```

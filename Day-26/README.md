# Day 26 — FastAPI Request, Path & Query Parameters

| Field | Details |
| :--- | :--- |
| **Date** | Monday, 28 Dec 2026 |
| **Topic** | Request, path & query parameters |
| **Section** | 4. Python, FastAPI & Streamlit |
| **Status** | ✅ Done |
| **Daily Rule** | 90 mins (`30m` Learn + `45m` Build + `15m` Notes) |

---

## 📖 What I Studied

- **Path Parameters (`/models/{model_id}`):** Required values embedded directly in the URL path to identify a specific resource (like a model ID, user ID, or chat session ID).
- **Query Parameters (`?tag=rag&limit=5`):** Optional key-value pairs after `?` used for filtering, pagination, or tuning inference knobs (`temperature`, `max_tokens`).
- **Request Body (`JSON`):** Structured payload sent on `POST`/`PUT` requests (like the user's `prompt` or `messages` list).
- **Parameter Validation (`Path()` & `Query()`):** FastAPI enforces constraints (`ge=0.0`, `le=2.0`, `min_length=2`) automatically and returns clear `422` errors on bad input.

---

## 🛠️ What I Built — FastAPI Routes with Path, Query & Body Params

| Route | Parameter Types Used | Validation Rules | Example Request |
| :--- | :--- | :--- | :--- |
| **`GET /models/{model_id}`** | **Path** (`model_id`) | `min_length=2` | `/models/gemini-2.5-flash` |
| **`GET /prompts`** | **Query** (`tag`, `limit`) | `limit: int = Query(5, ge=1, le=50)` | `/prompts?tag=rag&limit=2` |
| **`POST /models/{model_id}/ask`** | **Path** + **Query** + **JSON Body** | `temperature: float = Query(0.2, ge=0.0, le=2.0)` | `/models/gemini-2.5-flash/ask?temperature=0.2` + `{"prompt": "..."}` |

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

---

## 🔑 Key Points

1. **Path = Identity, Query = Options/Filters:** Put required resource IDs in the path (`/models/{id}`); put optional filters, limits, and tuning flags in query params (`?limit=10`).
2. **Route Order Matters:** Static paths like `/models/list` must be declared **before** `/models/{model_id}`, or FastAPI will match `"list"` as a `model_id`.
3. **Automatic `422` Validation:** Using `Path()` and `Query()` constraints (`ge`, `le`, `min_length`) prevents invalid numbers like `temperature=99` from ever reaching your LLM logic.
4. **Interactive `/docs`:** FastAPI Swagger UI automatically renders input boxes for every Path, Query, and JSON Body field.

---

## 💻 Code / Output

- [code/app.py](./code/app.py) — FastAPI app implementing Path, Query, and combined Path + Query + JSON Body routes.
- [code/test_params_dryrun.py](./code/test_params_dryrun.py) — Verification script testing all 3 routes + validation constraints.
- [output/params_test_output.txt](./output/params_test_output.txt) — Verified output for valid & invalid parameter cases.
- [output/day26_visual.png](./output/day26_visual.png) — Visual breakdown of Path vs. Query vs. Request Body.
- See [notes.md](./notes.md) for parameter comparison and validation notes.

---

## ❓ Doubts

- None for Day 26.

---

## ➡️ Next Day

- **Day 27 (Tuesday, 29 Dec 2026):** *Request & response models with Pydantic*.

---

## 🇮🇳 Hinglish Explanation (Easy Samajh)

- **Path vs Query Parameters ka simple fark:**
  - **Path Parameter (`/models/{model_id}`):** URL ke andar hi fixed hissa hota hai — yeh **required** hai aur batata hai *kaunsa item* chahiye (jaise `gemini-2.5-flash`).
  - **Query Parameter (`?temperature=0.2&limit=5`):** `?` ke baad aata hai — yeh **optional** filter ya setting hoti hai (agar na bhejo toh default value lag jaati hai).
  - **Request Body:** `POST` request mein bada JSON data (jaise user ka `prompt`) body mein bhejte hain.
- **Validation ka faayda:** Agar koi `temperature=50` bheje, toh FastAPI ka `Query(ge=0.0, le=2.0)` usko code tak pahunchne se pehle hi **422 Error** dekar rok deta hai!

---

## 🖼️ Visual Badges, Image & Live Flow

![FastAPI](https://img.shields.io/badge/FastAPI-Path_%26_Query_Params-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Validation](https://img.shields.io/badge/Validation-HTTP_422_Auto-F59E0B?style=for-the-badge)

![Day 26 FastAPI Path and Query Parameters Visualization](./output/day26_visual.png)

```mermaid
flowchart LR
    REQ["🌐 HTTP Request<br/>POST /models/gemini-2.5-flash/ask?temperature=0.2"] --> P["📍 Path: model_id"]
    REQ --> Q["🔎 Query: temperature=0.2"]
    REQ --> B["📦 JSON Body: {prompt}"]
    P --> VAL{"🛡️ FastAPI Validation"}
    Q --> VAL
    B --> VAL
    VAL -- "Valid" --> HAND["✅ Route Handler -> 200 JSON"]
    VAL -- "Out of range / Bad type" --> ERR["❌ Auto 422 Validation Error"]
```

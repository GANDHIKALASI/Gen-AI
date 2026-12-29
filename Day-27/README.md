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

---

## 🛠️ What I Built — Strict Pydantic Schemas & Invalid Input Tests

### 1. Strict Request & Response Models (`code/schemas.py`)
- **`ChatRequest`:** `prompt` (`min_length=3, max_length=2000`, non-blank), `model` (`Literal[...]` allow-list), `temperature` (`0.0 <= T <= 2.0`), `max_tokens` (`1 <= N <= 4096`).
- **`ChatResponse`:** `model`, `answer`, `tokens_used` (only public fields returned via `response_model=ChatResponse`).

### 2. Invalid Input Test Matrix (`test_pydantic_dryrun.py`)

| # | Test Input | Expected Result | Validation Reason |
| :---: | :--- | :--- | :--- |
| **1** | Valid `{"prompt": "Explain Pydantic", "temperature": 0.2}` | ✅ **200 PASS** | All constraints satisfied |
| **2** | Blank prompt `{"prompt": "   "}` | ❌ **422 FAIL** | `@field_validator` rejects whitespace-only prompt |
| **3** | Bad temp `{"prompt": "Hi", "temperature": 3.5}` | ❌ **422 FAIL** | `temperature` must be `<= 2.0` (and `prompt` too short) |
| **4** | Unknown model `{"prompt": "Hello", "model": "bad-llm"}` | ❌ **422 FAIL** | Not in allowed `Literal` model list |
| **5** | Negative tokens `{"prompt": "Hello", "max_tokens": -10}` | ❌ **422 FAIL** | `max_tokens` must be `>= 1` |

---

## 🔑 Key Points

1. **Validate at the API Boundary:** Never write manual `if "prompt" not in data:` checks — let Pydantic `BaseModel` + `Field()` do it declaratively.
2. **Always Set `max_length` & `le`:** Bounds like `max_length=2000` and `max_tokens <= 4096` protect your LLM bill from abuse.
3. **Use `response_model` for Safety:** Even if your handler dict contains `internal_debug_id`, FastAPI's `response_model=ChatResponse` strips any extra fields automatically.
4. **Reusable Across the GenAI Stack:** The exact same Pydantic models work for FastAPI, LLM Structured Outputs, and Agent tool schemas.

---

## 💻 Code / Output

- [code/schemas.py](./code/schemas.py) — Strict `ChatRequest` and `ChatResponse` Pydantic models with `Field(...)` and `@field_validator`.
- [code/app.py](./code/app.py) — FastAPI `POST /chat` endpoint wired with `ChatRequest` and `response_model=ChatResponse`.
- [code/test_pydantic_dryrun.py](./code/test_pydantic_dryrun.py) — Test suite exercising 1 valid + 4 invalid inputs.
- [output/pydantic_test_output.txt](./output/pydantic_test_output.txt) — Verified validation output.
- [output/day27_visual.png](./output/day27_visual.png) — Visual diagram of `ChatRequest` gatekeeper and `ChatResponse` filter.
- See [notes.md](./notes.md) for Pydantic `Field()` and validator notes.

---

## ❓ Doubts

- None for Day 27.

---

## ➡️ Next Day

- **Day 28 (Wednesday, 30 Dec 2026):** *Async endpoints in FastAPI*.

---

## 🇮🇳 Hinglish Explanation (Easy Samajh)

- **Pydantic kya karta hai?** Bilkul ek **strict security guard** ki tarah! FastAPI mein jab user JSON bhejta hai, toh Pydantic pehle hi check kar leta hai:
  - Kya `prompt` khali ya bahut chhota toh nahi? (`min_length=3`)
  - Kya `temperature` `0.0` se `2.0` ke beech hi hai? (`ge=0.0, le=2.0`)
  - Kya `model` allowed list mein hai? (`Literal[...]`)
- **Agar kuch galat hua toh?** Request tumhare LLM code tak pahunchti hi nahi — Pydantic turant **422 Validation Error** bhej kar API bill bacha leta hai!
- **`response_model` ka magic:** Response bhejte waqt `ChatResponse` sirf allowed public fields bhejta hai, aur koi internal/secret field leak nahi hone deta!

---

## 🖼️ Visual Badges, Image & Live Flow

![Pydantic](https://img.shields.io/badge/Validation-Pydantic_v2-E92063?style=for-the-badge&logo=pydantic&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-response__model-009688?style=for-the-badge&logo=fastapi&logoColor=white)

![Day 27 Pydantic Request and Response Models Visualization](./output/day27_visual.png)

```mermaid
flowchart LR
    IN["📩 Raw JSON Body"] --> REQ{"🛡️ ChatRequest (Pydantic)<br/>Field() + Literal + validator"}
    REQ -- "Invalid" --> E422["❌ HTTP 422 Validation Error<br/>(LLM Not Called!)"]
    REQ -- "Valid" --> HAND["⚙️ FastAPI /chat Handler"]
    HAND --> RES["🧹 response_model=ChatResponse<br/>Strips internal fields"]
    RES --> OUT["✅ Clean 200 JSON"]
```

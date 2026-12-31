# 📅 Day 29 — Environment variables & API key management

| Field | Details |
| :--- | :--- |
| **Date** | Thursday, 31 Dec 2026 |
| **Topic** | Environment variables & API key management |
| **Section** | 4. Python, FastAPI & Streamlit |
| **Status** | ✅ Done |
| **Daily Rule** | 30m Learn + 45m Build + 15m Notes |

---

## 📖 What I Studied

- **Why Environment Variables Matter in GenAI:**
  - LLM SDKs (`openai`, `anthropic`, `google-genai`) authenticate with paid API keys; hard-coding keys in Python files risks permanent leakage in Git history and unauthorized billing spikes.
  - Separating **code** (committed) from **configuration/secrets** (injected via environment) follows the **12-Factor App** methodology and works identically across local dev, Docker, and cloud deployments.
- **`.env` + `.gitignore` + `env.example` Workflow:**
  - `.env` stores local secrets (`OPENAI_API_KEY`, `GEMINI_API_KEY`) and is strictly ignored by `.gitignore` (`.env` and `.env.*`).
  - `env.example` is committed to Git with placeholder values so teammates know which variables are required without exposing real credentials.
- **Loading & Validating Secrets in Python:**
  - `os.getenv("KEY")` reads process environment variables; `python-dotenv` (`load_dotenv()`) loads `.env` files during local development.
  - `pydantic-settings` (`BaseSettings`) provides typed, **fail-fast** startup validation so missing keys crash immediately with a clear error rather than failing mid-request.
- **Secret Hygiene & Log Masking:**
  - Never print raw API keys in logs, FastAPI responses, or stack traces — always mask secrets (e.g., `sk-de***cted`) and never commit `.env` files.

---

## 🛠️ What I Built

Built a centralized configuration & API key management module (`Day-29/code/config.py`), a safe template (`Day-29/code/env.example`), and a verification suite (`Day-29/code/test_env_config.py`) that tests fail-fast validation, secret masking, and `.gitignore` protection.

### Components Implemented

| Component | File | Purpose |
| :--- | :--- | :--- |
| **Template File** | `Day-29/code/env.example` | Documents required env vars (`OPENAI_API_KEY`, `GEMINI_API_KEY`, `APP_ENV`, `REQUEST_TIMEOUT_S`) with placeholders |
| **Config Loader** | `Day-29/code/config.py` | Loads `.env` (`load_dotenv` + stdlib fallback), validates required keys (fail-fast), and masks secrets |
| **Verification Suite** | `Day-29/code/test_env_config.py` | Tests valid loading, missing-key `EnvironmentError`, placeholder rejection, secret masking, and `.gitignore` rules |

### Security & Validation Checks

| Check | Expected Behavior | Verified Result |
| :--- | :--- | :---: |
| **Load from temp `.env`** | Parses key-value pairs cleanly into `Settings` | ✅ Passed |
| **Missing required key** | Raises `EnvironmentError` at startup (fail-fast) | ✅ Passed |
| **Placeholder key check** | Rejects `your-api-key-here` placeholder values | ✅ Passed |
| **Secret masking** | `sk-demo-1234567890abcdef` → `sk-de***cdef` | ✅ Passed |
| **`.gitignore` guard** | Confirms `.env` and `.env.*` are git-ignored | ✅ Passed |

---

## 💡 Key Points

- Never hard-code API keys in `.py` files, notebooks, or FastAPI defaults — read them from `os.getenv()` or a typed `Settings` object.
- Always commit `env.example` (with dummy placeholders) and ignore `.env` / `.env.*` in `.gitignore`.
- Validate required keys at **application startup** (fail-fast) instead of letting requests fail at runtime with cryptic `401 Unauthorized` errors.
- Mask secrets in logs and health/debug endpoints (`sk-de***cdef`), and rotate any key immediately if it ever touches Git history.

---

## 📂 Code / Output

- **Notes:** [notes.md](./notes.md)
- **Env Template:** [code/env.example](./code/env.example)
- **Config Loader:** [code/config.py](./code/config.py)
- **Verification Script:** [code/test_env_config.py](./code/test_env_config.py)
- **Verified Output Log:** [output/env_config_output.txt](./output/env_config_output.txt)
- **Visual Diagram:** [output/day29_visual.png](./output/day29_visual.png)

---

## ❓ Doubts / Open Questions

- In multi-environment deployments (`dev`, `staging`, `prod`), when should I switch from `.env` files to AWS Secrets Manager / GCP Secret Manager + IAM roles?

---

## ➡️ Next Day

- **Day 30 (Fri, 01 Jan 2027):** Error handling & HTTP status codes (`HTTPException`, custom exception handlers, and clean error schemas in FastAPI).

---

## 🇮🇳 Hinglish Explanation

Socho aapke paas ghar ki **almirah ki chabi** (API key) hai:
- **Hard-code karna** = chabi ko ghar ke main gate par chipka dena aur photo Instagram (GitHub) par daal dena! Koi bhi use karke aapka bill badha sakta hai.
- **`.env` file** = chabi ko apne personal locker mein rakhna, aur `.gitignore` us locker par tala laga deta hai taaki Git kabhi use upload na kare.
- **`env.example`** = ek khali checklist jisme likha hota hai *"yahan OpenAI key aur Gemini key chahiye"* — taaki team ke baaki log apni-apni chabi daal sakein.

Aur `config.py` startup par hi check kar leta hai ki sab chabiyan maujood hain ya nahi — agar koi key missing hai, toh app turant clear error dekar ruk jaata hai!

---

## 📊 Visual Summary & Live Flow

![Day 29](https://img.shields.io/badge/Day-29-0ea5e9?style=for-the-badge)
![Topic](https://img.shields.io/badge/Topic-Env_&_API_Keys-10b981?style=for-the-badge)
![Security](https://img.shields.io/badge/Security-Fail--Fast_Config-f59e0b?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Done-22c55e?style=for-the-badge)

![Day 29 Environment Variables & API Keys](./output/day29_visual.png)

```mermaid
flowchart LR
    E[".env (Local, Git-Ignored)"] --> L["load_dotenv() / Config Loader"]
    P["Cloud Secret Manager (Prod)"] --> L
    L --> V{"Required Keys Valid?"}
    V -- No --> F["Fail Fast: Raise EnvironmentError"]
    V -- Yes --> S["Typed Settings Object"]
    S --> A["FastAPI / LLM Client"]
    S --> M["Masked Logs (sk-de***cdef)"]
```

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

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

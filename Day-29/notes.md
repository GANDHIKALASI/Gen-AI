# 📝 Day 29 Notes — Environment Variables & API Key Management

## 1. Why Never Hard-Code Secrets

| Risk | What Happens | Prevention |
| :--- | :--- | :--- |
| **Git History Leak** | Even if you delete a key in a later commit, it remains in `git log` | Keep keys in `.env` and add `.env` + `.env.*` to `.gitignore` |
| **Automated Scrapers** | Bots scan public GitHub commits within seconds for `sk-...` tokens | Use environment variables + secret scanning (`gitleaks` / GitHub Push Protection) |
| **Environment Mix-Ups** | Hard-coded dev keys accidentally hit prod quotas or vice versa | Inject env-specific values (`dev`, `staging`, `prod`) externally |

### `.env` vs `env.example`
- **`.env`:** Local-only file containing real API keys. **Never committed.**
- **`env.example`:** Committed template listing required keys with safe placeholder values (`OPENAI_API_KEY=your-openai-key-here`).

---

## 2. Loading & Validating Config in Python

| Approach | How It Works | Best For |
| :--- | :--- | :--- |
| **`os.getenv("KEY")`** | Reads process env vars directly (stdlib) | Minimal scripts & Docker/cloud containers |
| **`python-dotenv`** | `load_dotenv()` loads `.env` into `os.environ` | Local development |
| **`pydantic-settings`** | `BaseSettings` auto-loads `.env` + validates types/required fields | Production FastAPI apps (fail-fast startup) |

### Secret Masking & Incident Response Checklist
1. **Mask before logging:** `mask_secret(key)` keeps only prefix/suffix (`sk-de***cdef`).
2. **Fail fast:** Validate all required keys on app boot, not when a user hits `/chat`.
3. **If a key leaks:**
   - **Revoke / rotate** the key immediately in the provider dashboard (OpenAI / Google AI Studio).
   - Remove the secret from Git history (`git filter-repo`) if needed — rotation is still mandatory.

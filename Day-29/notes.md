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

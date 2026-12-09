# Day 07 — Google Colab + LLM SDKs; First LLM API Call

| Field | Details |
| :--- | :--- |
| **Date** | Wednesday, 9 Dec 2026 |
| **Topic** | Google Colab + LLM SDKs; first LLM API call |
| **Section** | 1. Intro to GenAI |
| **Status** | ✅ Done |
| **Daily Rule** | 90 mins (`30m` Learn + `45m` Build + `15m` Notes) |

---

## 📖 What I Studied

- **Google Colab Basics:** Learned how to use Google Colab notebooks (free cloud Python runtime, `!pip install`, and the **Secrets** sidebar `userdata.get()` for safe API key storage).
- **Official LLM SDKs:** Explored how Python SDKs wrap raw HTTP `POST` calls into clean methods — `google-genai` (Gemini), `openai` (GPT), and `anthropic` (Claude).
- **API Key Hygiene:** Practiced loading keys via `.env` (`python-dotenv`) locally or Colab `userdata` in notebooks, and never committing secrets to GitHub.

---

## 🛠️ What I Built — LLM SDKs Comparison & First API Call

| Provider | Python Package | Client Init | Env Variable | First Call Method |
| :--- | :--- | :--- | :--- | :--- |
| **Google Gemini** | `google-genai` | `genai.Client(api_key=...)` | `GEMINI_API_KEY` | `client.models.generate_content(...)` |
| **OpenAI (GPT)** | `openai` | `OpenAI(api_key=...)` | `OPENAI_API_KEY` | `client.responses.create(...)` / `chat.completions.create(...)` |
| **Anthropic (Claude)** | `anthropic` | `Anthropic(api_key=...)` | `ANTHROPIC_API_KEY` | `client.messages.create(...)` |
| **Open-Weight (Local/Groq)** | `openai` / `groq` | `OpenAI(base_url=..., api_key=...)` | `GROQ_API_KEY` | OpenAI-compatible `chat.completions.create(...)` |

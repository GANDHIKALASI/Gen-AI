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

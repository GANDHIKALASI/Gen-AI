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

---

## 🔑 Key Points

1. **SDKs Save Boilerplate:** Under the hood, every LLM SDK sends an HTTPS `POST` JSON request with your `Authorization` / `x-goog-api-key` header and parses the response object.
2. **OpenAI-Compatible Standard:** Many providers (Groq, Together, Ollama, vLLM) support the `openai` Python SDK simply by changing `base_url` and `api_key`.
3. **Never Hardcode API Keys:** Always use `.env` locally (ignored via `.gitignore`) or **Colab Secrets (`userdata.get`)** in notebooks.
4. **Section 1 Complete!** Days 1–7 covered GenAI foundations, AI vs ML vs DL vs GenAI, real-world use cases, LLM types/families, and making the first API call.

---

## 💻 Code / Output

- [code/first_llm_call.py](./code/first_llm_call.py) — Clean Python script demonstrating a first LLM API call using environment variables with a safe dry-run mode.
- [code/first_llm_call_colab.ipynb](./code/first_llm_call_colab.ipynb) — Ready-to-run Google Colab notebook using `userdata` secrets and `google-genai`.
- [output/api_call_trace.txt](./output/api_call_trace.txt) — Verified execution trace from running `first_llm_call.py`.
- See [notes.md](./notes.md) for Colab setup, SDK snippets, and Section 1 wrap-up.

---

## ❓ Doubts

- None for Day 07.

---

## ➡️ Next Day

- **Day 8 (Thursday, 10 Dec 2026) — Section 2: LLM Deep Dive:** *What is a language model? How ChatGPT-like apps work + Next-token prediction + tokens & tokenization*.

---

## 🇮🇳 Hinglish Explanation (Easy Samajh)

- **Google Colab kya hai?** Browser mein chalne wala free Python notebook — bina kuch install kiye seedha code likho aur run karo.
- **LLM SDK kya hota hai?** SDK (Software Development Kit) ek ready-made Python library hai (`google-genai`, `openai`, `anthropic`) jo tumhare prompt ko API ke through model tak bhejti hai aur clean answer wapas laati hai — bina raw HTTP requests likhe.
- **API Key Safety Rule:** Apni API key kabhi code mein paste mat karo! Local machine pe `.env` file mein rakho (jo `.gitignore` mein ho), aur Google Colab mein left sidebar ke **🔑 Secrets** (`userdata.get('GEMINI_API_KEY')`) mein save karo.
- **Best Example:** Colab kholo → `!pip install google-genai` chalao → `userdata.get('GEMINI_API_KEY')` se client banao → `"Explain GenAI in 1 line"` bhejo → turant live AI response screen pe aa jaata hai!

---

## 🖼️ Visual Badges & Live Flow

![Google Colab](https://img.shields.io/badge/Google_Colab-Notebook-F9AB00?style=for-the-badge&logo=googlecolab&logoColor=white)
![Python](https://img.shields.io/badge/Python-LLM_SDKs-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Gemini](https://img.shields.io/badge/Google_GenAI-SDK-4285F4?style=for-the-badge&logo=googlegemini&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-SDK-412991?style=for-the-badge&logo=openai&logoColor=white)

```mermaid
sequenceDiagram
    participant U as 👤 Developer (Colab / Python)
    participant S as 🔑 Secrets (.env / userdata)
    participant SDK as 📦 LLM SDK (google-genai / openai)
    participant API as ☁️ LLM API Server

    U->>S: Load API Key safely
    S-->>U: GEMINI_API_KEY / OPENAI_API_KEY
    U->>SDK: client.models.generate_content(prompt)
    SDK->>API: HTTPS POST (JSON + Auth Header)
    API-->>SDK: Generated Text + Token Usage
    SDK-->>U: Print response.text
```

### 🖼️ How It Works (Visual Diagram)

![Day 07 Visual Diagram](./output/day07_visual.png)

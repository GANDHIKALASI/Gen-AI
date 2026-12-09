# Day 07 Notes — Google Colab + LLM SDKs & First API Call

## 1. Google Colab Setup Checklist

1. Open [colab.research.google.com](https://colab.research.google.com) and create a new notebook.
2. Click the **🔑 Secrets** icon in the left sidebar.
3. Add `GEMINI_API_KEY` (or `OPENAI_API_KEY`) and toggle **Notebook access** ON.
4. Read the secret safely in Python:
   ```python
   from google.colab import userdata
   api_key = userdata.get("GEMINI_API_KEY")
   ```
5. Never print `api_key` in cell outputs and never paste keys directly into `.ipynb` or `.py` files.

---

## 2. Local Environment Secret Pattern

- Store keys in `.env` (already listed in `.gitignore` so it never reaches GitHub).
- Load them in Python using `python-dotenv` or `os.environ.get("GEMINI_API_KEY")`.

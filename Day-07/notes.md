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

---

## 3. First API Call Snippets (3 Major SDKs)

### Google Gemini (`google-genai`)
```python
from google import genai

client = genai.Client(api_key=api_key)
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Explain Generative AI in one crisp sentence."
)
print(response.text)
```

### OpenAI (`openai`)
```python
from openai import OpenAI

client = OpenAI(api_key=api_key)
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": "Explain Generative AI in one crisp sentence."}]
)
print(response.choices[0].message.content)
```

---

## 4. Section 1 Wrap-Up (Days 1–7)

- Understood GenAI vs Traditional AI, ML, and Deep Learning.
- Mapped 10 real-world GenAI use cases and picked 3 career focus areas.
- Compared closed (`GPT`, `Claude`, `Gemini`) and open-weight/API (`Llama`, `Mistral`, `Qwen`, `Phi`, `Grok`) families.
- Ready for **Section 2: LLM Deep Dive** starting Day 8!

# Day 04 — Introduction to LLMs & Types of LLMs

| Field | Details |
| :--- | :--- |
| **Date** | Sunday, 6 Dec 2026 |
| **Topic** | Introduction to LLMs + types of LLMs |
| **Section** | 1. Intro to GenAI |
| **Status** | ✅ Done |
| **Daily Rule** | 90 mins (`30m` Learn + `45m` Build + `15m` Notes) |

---

## 📖 What I Studied

- **What an LLM Is:** A Large Language Model is a deep-learning model (usually Transformer-based) trained on massive text/multimodal datasets to predict the next token and generalize across tasks like writing, coding, summarizing, and reasoning.
- **Types of LLMs:**
  - **Open-Weight vs. Closed (Proprietary) LLMs**
  - **General-Purpose vs. Specialized / Domain LLMs**
  - **Base (Pre-trained) vs. Instruct / Chat vs. Reasoning Models**
  - **Text-Only vs. Multimodal LLMs**

---

## 🛠️ What I Built — Open vs. Closed & General vs. Specialized Comparison

### 1. Open-Weight vs. Closed (API-Only) LLMs

| Dimension | Open-Weight LLMs | Closed / Proprietary LLMs |
| :--- | :--- | :--- |
| **Examples** | Llama, Mistral, Qwen, DeepSeek, Phi | GPT-4o / o3, Claude, Gemini |
| **Weights & Hosting** | Downloadable weights; self-host on local GPU or cloud | Hosted behind vendor APIs; weights are private |
| **Data Privacy** | Full control — data never leaves your infra | Data sent to vendor API (depends on enterprise terms) |
| **Customization** | Full fine-tuning (LoRA/QLoRA), custom quantization | Limited to prompting, RAG, or vendor fine-tuning APIs |
| **Cost & Ops** | Pay for GPU/hosting; cheaper at high scale, more ops work | Pay-per-token; zero infra setup, fast to ship |

### 2. General-Purpose vs. Specialized LLMs

| Dimension | General-Purpose LLMs | Specialized / Domain LLMs |
| :--- | :--- | :--- |
| **Examples** | Gemini, GPT-4o, Claude Sonnet, Llama 3 | CodeLlama / Qwen-Coder (code), Med-PaLM (medical), FinGPT (finance) |
| **Strengths** | Broad knowledge, flexible across many tasks | Higher accuracy and terminology precision in one domain |
| **Model Size** | Usually large (70B–frontier scale) | Often smaller and faster (7B–32B) for targeted tasks |
| **Best Used When** | Building general assistants, multi-task workflows, prototypes | Running focused tasks (coding, SQL, medical/legal) with lower latency/cost |

---

## 🔑 Key Points

1. **Open-Weight ≠ Always Free:** Weights may be downloadable, but you still pay for GPUs, memory, and serving infrastructure (vLLM, Ollama, TGI).
2. **Base vs. Instruct:** A base model completes text; an instruct/chat model is fine-tuned (SFT + RLHF/DPO) to follow user instructions safely.
3. **Right-Sizing Matters:** Don't use a giant frontier model for every task — specialized or smaller models often win on latency and cost.

---

## 💻 Code / Output

- `code/` — Reserved for code experiments (`.gitkeep`).
- `output/` — Reserved for outputs/artifacts (`.gitkeep`).
- See [notes.md](./notes.md) for LLM taxonomy and selection guidelines.

---

## ❓ Doubts

- None for Day 04.

---

## ➡️ Next Day

- **Day 5 (Monday, 7 Dec 2026):** *LLM families: GPT, Claude, Gemini* — Compare strengths, pricing, and context in a table.

---

## 🇮🇳 Hinglish Explanation (Easy Samajh)

- **LLM kya hai?** LLM ek bada neural network hai jo next-word predict karke text, code, aur reasoning kar sakta hai.
- **Open-Weight vs Closed LLMs:**
  - **Closed (GPT, Claude, Gemini):** Company ke servers pe chalte hain, API key lagao aur turant use karo. Quality top hoti hai, par data vendor ke API pe jaata hai.
  - **Open-Weight (Llama, Qwen, Mistral):** Inke weights download kar sakte ho aur apne GPU/server pe chala sakte ho. Full privacy aur custom fine-tuning milti hai, par server khud manage karna padta hai.
- **General vs Specialized:** General model sab kuch kar leta hai (chat, coding, writing), jabki Specialized model kisi **ek kaam** (jaise sirf coding ya medical) mein fast aur accurate hota hai.
- **Best Example:** Agar ek bank ko apna private customer data bahar nahi bhejna hai, toh woh **Open-Weight (Llama/Qwen)** apne private cloud pe chalayega; aur agar ek startup ko 2 din mein app launch karni hai, toh woh **Closed API (Gemini/GPT/Claude)** use karega!

---

## 🖼️ Visual Badges & Live Flow

![OpenWeight](https://img.shields.io/badge/Open_Weight-Llama_%7C_Qwen_%7C_Mistral-F59E0B?style=for-the-badge)
![ClosedAPI](https://img.shields.io/badge/Closed_API-GPT_%7C_Claude_%7C_Gemini-3B82F6?style=for-the-badge)

```mermaid
flowchart TD
    Q["🚀 Need an LLM for your App"] --> D{"Data Privacy / Self-Host<br/>Required?"}
    D -- "Yes (Full Control)" --> OW["🔓 Open-Weight LLM<br/>(Llama, Qwen, Mistral)<br/>Self-hosted on vLLM / Ollama"]
    D -- "No (Ship Fast)" --> CL["🔐 Closed API LLM<br/>(GPT, Claude, Gemini)<br/>Pay-per-token API"]
    OW --> S{"Task Type?"}
    CL --> S
    S -- "Multi-task" --> G["🌐 General-Purpose Model"]
    S -- "Focused (Code/SQL/Med)" --> SP["🎯 Specialized Model"]
```

### 🖼️ How It Works (Visual Diagram)

![Day 04 Visual Diagram](./output/day04_visual.png)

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

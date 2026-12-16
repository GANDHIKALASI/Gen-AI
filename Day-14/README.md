# Day 14 — Inference: How an LLM Generates a Response Step by Step

| Field | Details |
| :--- | :--- |
| **Date** | Wednesday, 16 Dec 2026 |
| **Topic** | Inference — how an LLM generates a response, step by step |
| **Section** | 2. LLM Deep Dive |
| **Status** | ✅ Done |
| **Daily Rule** | 90 mins (`30m` Learn + `45m` Build + `15m` Notes) |

---

## 📖 What I Studied

- **Two Phases of LLM Inference:**
  1. **Prefill Phase:** Processes all input prompt tokens **in parallel**, populates the **KV-Cache**, and produces the very first output token (**TTFT** — Time To First Token).
  2. **Decode Phase:** Generates **one token at a time** autoregressively using the KV-Cache (**TPOT** — Time Per Output Token).
- **Stop Conditions:** Generation ends when the model emits an `<EOS>` (End-of-Sequence) token, hits `max_output_tokens`, or matches a custom `stop_sequence`.
- **Streaming:** Instead of waiting for the whole paragraph, servers stream each decoded token immediately over SSE (`Server-Sent Events`).

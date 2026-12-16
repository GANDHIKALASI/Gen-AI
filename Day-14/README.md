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

---

## 🛠️ What I Built — Tracing One Prompt Step by Step

Prompt: **`"The capital of France is"`**

| Step | Stage | What Happens Inside the LLM | Output / State |
| :---: | :--- | :--- | :--- |
| **1** | **Tokenize** | BPE tokenizer splits text into subword IDs | `["The", " capital", " of", " France", " is"]` (5 tokens) |
| **2** | **Prefill (Parallel)** | All 5 tokens run through Transformer layers at once; Keys & Values saved to **KV-Cache** | `KV-Cache = 5 entries`; logits for token #6 |
| **3** | **Decode Step 1** | Softmax picks highest-probability next token (`" Paris"`, `94.2%`); streamed to user | Sequence = 6 tokens (`KV-Cache = 6`) |
| **4** | **Decode Step 2** | Only `" Paris"` passes through layers (attending to cached K,V); predicts `"."` (`89.0%`) | Sequence = 7 tokens (`KV-Cache = 7`) |
| **5** | **Decode Step 3** | Predicts `<EOS>` (`97.5%`) → **Stop condition triggered!** | Loop terminates |
| **6** | **Detokenize** | Output IDs converted back to clean UTF-8 text | **`" Paris."`** |

---

## 🔑 Key Points

1. **Prefill = Compute-Bound, Decode = Memory-Bound:** Prefill parallelizes across all prompt tokens; Decode generates 1 token at a time and is limited by how fast GPU memory bandwidth reads weights + KV-cache.
2. **KV-Cache Prevents Rework:** Caching past Key and Value vectors avoids recomputing the entire prompt at every generated token.
3. **TTFT vs. TPOT:** Users judge chat responsiveness by **TTFT** (how fast the first word appears) and **TPOT / tokens-per-sec** (how fast words stream).
4. **Always Set `max_output_tokens`:** Prevents runaway cost/latency if the model fails to emit `<EOS>` quickly.

---

## 💻 Code / Output

- [code/inference_tracer.py](./code/inference_tracer.py) — Python simulator tracing `"The capital of France is"` through Tokenize → Prefill (KV-Cache) → Decode steps → `<EOS>` → Detokenize.
- [output/inference_trace.txt](./output/inference_trace.txt) — Verified step-by-step trace output from `inference_tracer.py`.
- [output/day14_visual.png](./output/day14_visual.png) — Visual diagram of Prefill, Decode, and KV-Cache.
- See [notes.md](./notes.md) for latency metrics (`TTFT`, `TPOT`) and inference bottlenecks.

---

## ❓ Doubts

- None for Day 14.

---

## ➡️ Next Day

- **Day 15 (Thursday, 17 Dec 2026):** *Temperature, Top-K, Top-P, max output tokens, deterministic vs non-deterministic* — Experiment: same prompt, 3 temperatures, compare.

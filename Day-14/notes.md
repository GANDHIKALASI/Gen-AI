# Day 14 Notes — LLM Inference Step by Step

## 1. Prefill vs. Decode Phase

| Dimension | Phase 1: Prefill | Phase 2: Decode |
| :--- | :--- | :--- |
| **Input** | Entire prompt (`N` tokens) at once | 1 newly generated token at a time |
| **Execution** | Parallel across all prompt tokens | Sequential loop (1 step per output token) |
| **Bottleneck** | **Compute-bound** (GPU FLOPs / matrix multiplications) | **Memory-bandwidth-bound** (loading weights + KV-Cache) |
| **Key Metric** | **TTFT** (Time To First Token) | **TPOT** (Time Per Output Token) / Tokens per sec |

---

## 2. How KV-Cache Works

- Each Transformer layer computes `Key (K)` and `Value (V)` vectors for every token.
- During **Prefill**, `K` and `V` for all prompt tokens are stored in GPU VRAM (**KV-Cache**).
- During **Decode**, the new token only computes its own `Q, K, V`, appends `K, V` to the cache, and attends over all cached entries — turning $O(N^2)$ per-step work into $O(N)$!

---

## 3. Production Inference Metrics

- **TTFT (Time To First Token):** Latency from sending the request until the first token arrives (driven by prompt length + prefill speed).
- **TPOT (Time Per Output Token):** Average time between consecutive generated tokens (e.g., `15 ms/token` ≈ `66 tokens/sec`).
- **Total Latency:** $\text{TTFT} + (\text{Output Tokens} \times \text{TPOT})$.

---

## 4. Stop Conditions (`finish_reason`)

1. **`stop` (Natural Stop):** Model emits `<EOS>` or matches a user-supplied `stop_sequence`.
2. **`length` (Truncated):** Output hit `max_output_tokens` or `context_window` limit.
3. **`tool_calls`:** Model finished emitting structured arguments for a function/MCP call.

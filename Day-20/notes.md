# Day 20 Notes — Chain-of-Thought, Context Engineering & Evals

## 1. Chain-of-Thought (CoT) Variants

1. **Zero-Shot CoT:** Simply append *"Let's think step by step"* to unlock intermediate reasoning.
2. **Few-Shot CoT:** Provide 2–3 worked examples showing both the reasoning steps and the final answer.
3. **Structured Reasoning + Final Tag:** Ask the model to put scratchpad work in `<thinking>...</thinking>` and the final value in `<answer>...</answer>` (easy to parse in code!).
4. **Native Reasoning Models (`o1/o3`, `Gemini Thinking`, `Claude Extended Thinking`):** Built-in test-time compute where the model already performs hidden/structured reasoning before replying — you don't need verbose CoT hacks on those.

---

## 2. Context Engineering (The Big Picture)

- Prompting is just one slice of what enters the context window:
  `Context = System Rules + Memory + Retrieved RAG Chunks + Tool Definitions + Chat History + Current Query`
- **Four Rules of Context Engineering:**
  1. **Trim Noise:** Irrelevant docs degrade attention (*"context rot"*).
  2. **Put Key Instructions at Top/Bottom:** Avoid burying critical constraints in the middle.
  3. **Compress Long History:** Summarize older turns instead of sending 50 raw messages.
  4. **Ground Everything:** Cite sources or return `"Not found in context"`.

---

## 3. Evaluating Prompt Quality (4 Core Metrics)

1. **Task Accuracy:** % of test cases matching ground truth.
2. **Format / Schema Pass Rate:** % of responses passing `json.loads()` + Pydantic validation.
3. **Groundedness / Faithfulness:** No unsupported claims outside provided context.
4. **Latency & Token Cost:** Ensure CoT/context additions stay within SLA budget.

# Day 20 Notes — Chain-of-Thought, Context Engineering & Evals

## 1. Chain-of-Thought (CoT) Variants

1. **Zero-Shot CoT:** Simply append *"Let's think step by step"* to unlock intermediate reasoning.
2. **Few-Shot CoT:** Provide 2–3 worked examples showing both the reasoning steps and the final answer.
3. **Structured Reasoning + Final Tag:** Ask the model to put scratchpad work in `<thinking>...</thinking>` and the final value in `<answer>...</answer>` (easy to parse in code!).
4. **Native Reasoning Models (`o1/o3`, `Gemini Thinking`, `Claude Extended Thinking`):** Built-in test-time compute where the model already performs hidden/structured reasoning before replying — you don't need verbose CoT hacks on those.

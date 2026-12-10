# Day 08 Notes — Language Models, Next-Token Prediction & Tokenization

## 1. What Is a Language Model?

A language model learns the statistical structure of language by estimating:

$$P(t_n \mid t_1, t_2, \dots, t_{n-1})$$

Given a sequence of previous tokens, the model outputs a probability score for every token in its vocabulary (e.g., 50K–128K+ possible tokens) and picks/samples the next one.

---

## 2. Next-Token Prediction Loop (Autoregressive)

Example prompt: `"The sky is"`
1. Model predicts `"blue"` (highest probability) → new context: `"The sky is blue"`
2. Model predicts `"."` → new context: `"The sky is blue."`
3. Model predicts `<EOS>` (End of Sequence) → generation stops.

Every reply — whether a 1-line answer or a 200-line Python script — is built **one token at a time** in this loop.

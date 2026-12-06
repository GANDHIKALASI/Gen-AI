# Day 04 Notes — Introduction to LLMs & Types of LLMs

## LLM Taxonomy (4 Ways to Classify LLMs)

1. **Access Model:**
   - **Closed / Proprietary:** Accessed via API (GPT, Claude, Gemini). Best frontier quality, zero infra management.
   - **Open-Weight:** Weights published (Llama, Qwen, Mistral, Phi). Best for privacy, on-prem, and custom fine-tuning.
2. **Scope:**
   - **General-Purpose:** Handles chat, reasoning, writing, translation, and coding.
   - **Specialized:** Tuned for one domain — e.g., coding (Qwen-Coder, Codestral), embeddings, medical, or legal.
3. **Training Stage:**
   - **Base Model:** Raw next-token predictor trained on internet-scale text.
   - **Instruct / Chat Model:** Aligned with SFT + RLHF/DPO to follow instructions.
   - **Reasoning Model:** Trained to spend extra test-time compute ("thinking" tokens) on math, code, and logic.
4. **Modality:**
   - **Text-Only:** Text in → text out.
   - **Multimodal:** Accepts/generates combinations of text, images, audio, and video.

---

## Practical Selection Rule of Thumb

- **Prototype fast / need peak reasoning:** Start with a closed frontier API.
- **Need strict data privacy / high-volume low-cost inference:** Evaluate self-hosted open-weight or smaller specialized models.

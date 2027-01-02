"""
Day 31: Introduction to Streamlit — GenAI Prompt Playground
Demonstrates text, sidebar, selectbox, slider, number_input,
text_input, text_area, and button components.
Run with: streamlit run Day-31/code/app.py
"""

from typing import Dict

AVAILABLE_MODELS = ["gpt-4o-mini", "gemini-2.5-flash", "claude-3-5-haiku"]


def build_prompt_response(
    model: str,
    system_role: str,
    user_prompt: str,
    temperature: float,
    max_tokens: int,
) -> Dict[str, object]:
    """Pure-Python response builder (easy to swap with an OpenAI/FastAPI call)."""
    cleaned_prompt = user_prompt.strip()
    if not cleaned_prompt:
        raise ValueError("Prompt cannot be empty.")

    cleaned_role = system_role.strip() or "Helpful GenAI assistant"
    return {
        "model": model,
        "system_role": cleaned_role,
        "temperature": round(float(temperature), 2),
        "max_tokens": int(max_tokens),
        "prompt_preview": cleaned_prompt[:120],
        "reply": (
            f"[{model} | temp={temperature:.2f} | role='{cleaned_role}'] "
            f"Simulated answer for: {cleaned_prompt}"
        ),
    }


def render_app() -> None:
    import streamlit as st

    st.set_page_config(
        page_title="Day 31 — GenAI Prompt Playground",
        page_icon="🤖",
        layout="centered",
    )

    st.title("🤖 GenAI Prompt Playground")
    st.caption("Day 31: Streamlit intro + text, inputs, selectbox, slider, and button")

    with st.sidebar:
        st.subheader("Model Settings")
        model = st.selectbox("Model", options=AVAILABLE_MODELS, index=0)
        temperature = st.slider("Temperature", min_value=0.0, max_value=1.0, value=0.3, step=0.1)
        max_tokens = st.number_input("Max Tokens", min_value=64, max_value=2048, value=512, step=64)

    system_role = st.text_input(
        "System Role",
        value="Concise GenAI Engineering Tutor",
        help="Sets the persona for the assistant.",
    )
    user_prompt = st.text_area(
        "Your Prompt",
        placeholder="Explain how Streamlit reruns a script on every widget interaction...",
        height=140,
    )

    if st.button("Generate Response", type="primary"):
        if not user_prompt.strip():
            st.warning("Please enter a prompt before clicking Generate Response.")
            return

        result = build_prompt_response(
            model=model,
            system_role=system_role,
            user_prompt=user_prompt,
            temperature=temperature,
            max_tokens=int(max_tokens),
        )
        st.success("Response generated!")
        st.write(result["reply"])
        st.json(result)


if __name__ == "__main__":
    render_app()

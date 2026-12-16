"""Day 14: Step-by-step trace of one prompt through LLM inference."""

from __future__ import annotations


def tokenize(prompt: str) -> list[str]:
    """Split a prompt into illustrative subword-style tokens."""
    return prompt.strip().split()


def trace_inference(prompt: str, max_output_tokens: int = 8) -> str:
    """Simulate Tokenize -> Prefill (KV-Cache) -> Decode Loop -> Detokenize."""
    tokens = tokenize(prompt)
    kv_cache_size = len(tokens)

    print("=== Day 14: Step-by-Step LLM Inference Trace ===")
    print(f"Prompt         : {prompt!r}")
    print(f"[1] Tokenize   : {tokens} ({len(tokens)} tokens)")
    print(f"[2] Prefill    : Processed {len(tokens)} tokens in parallel -> KV-Cache={kv_cache_size}")

    # Simulated next-token distributions at each decode step
    decode_steps: list[list[tuple[str, float]]] = [
        [("Paris", 0.942), ("Lyon", 0.031), ("located", 0.015)],
        [(".", 0.890), (",", 0.072), ("!", 0.021)],
        [("<EOS>", 0.975), ("It", 0.015), ("The", 0.006)],
    ]

    generated: list[str] = []
    finish_reason = "length"

    for step_idx, candidates in enumerate(decode_steps, start=1):
        if len(generated) >= max_output_tokens:
            break
        chosen, prob = candidates[0]
        kv_cache_size += 1
        top_str = ", ".join(f"{tok!r}:{p*100:.1f}%" for tok, p in candidates)
        print(
            f"[3.{step_idx}] Decode : candidates=[{top_str}] -> "
            f"picked={chosen!r} ({prob*100:.1f}%) | KV-Cache={kv_cache_size}"
        )
        if chosen == "<EOS>":
            finish_reason = "stop"
            break
        generated.append(chosen)

    final_text = " ".join(generated).replace(" .", ".")
    print(f"[4] Detokenize : {final_text!r} (finish_reason={finish_reason})")
    return final_text


def main() -> None:
    """Run the Day 14 inference trace on a sample prompt."""
    trace_inference("The capital of France is")


if __name__ == "__main__":
    main()

"""Day 09: Nearest words via cosine similarity + context window overflow demo."""

from __future__ import annotations

import math

# 5-dimensional semantic vectors: [royalty, beverage, tech/code, medical, aerospace]
WORD_VECTORS: dict[str, list[float]] = {
    "king": [0.95, 0.05, 0.05, 0.05, 0.05],
    "queen": [0.94, 0.06, 0.05, 0.05, 0.04],
    "prince": [0.91, 0.05, 0.08, 0.05, 0.06],
    "monarch": [0.89, 0.04, 0.04, 0.04, 0.05],
    "coffee": [0.05, 0.96, 0.10, 0.05, 0.02],
    "espresso": [0.04, 0.95, 0.08, 0.05, 0.02],
    "tea": [0.06, 0.91, 0.05, 0.08, 0.02],
    "latte": [0.04, 0.90, 0.06, 0.04, 0.02],
    "python": [0.03, 0.08, 0.97, 0.04, 0.10],
    "javascript": [0.03, 0.07, 0.95, 0.04, 0.08],
    "coding": [0.04, 0.09, 0.94, 0.05, 0.09],
    "fastapi": [0.02, 0.06, 0.92, 0.03, 0.07],
    "doctor": [0.05, 0.05, 0.06, 0.96, 0.04],
    "nurse": [0.04, 0.06, 0.05, 0.95, 0.03],
    "hospital": [0.05, 0.04, 0.06, 0.93, 0.04],
    "medicine": [0.04, 0.05, 0.05, 0.91, 0.03],
    "rocket": [0.05, 0.02, 0.15, 0.03, 0.97],
    "spaceship": [0.05, 0.02, 0.14, 0.03, 0.96],
    "orbit": [0.04, 0.02, 0.12, 0.03, 0.94],
    "astronaut": [0.04, 0.03, 0.10, 0.06, 0.92],
}

TARGET_WORDS = ["king", "coffee", "python", "doctor", "rocket"]


def cosine_similarity(vec_a: list[float], vec_b: list[float]) -> float:
    """Compute cosine similarity between two equal-length vectors."""
    dot = sum(a * b for a, b in zip(vec_a, vec_b))
    norm_a = math.sqrt(sum(a * a for a in vec_a))
    norm_b = math.sqrt(sum(b * b for b in vec_b))
    if norm_a == 0.0 or norm_b == 0.0:
        return 0.0
    return dot / (norm_a * norm_b)


def nearest_words(target: str, top_k: int = 3) -> list[tuple[str, float]]:
    """Return top-k nearest words for target based on cosine similarity."""
    target_vec = WORD_VECTORS[target]
    scored = [
        (word, cosine_similarity(target_vec, vec))
        for word, vec in WORD_VECTORS.items()
        if word != target
    ]
    scored.sort(key=lambda item: item[1], reverse=True)
    return scored[:top_k]


def simulate_context_window(
    system_prompt: list[str],
    history_tokens: list[str],
    user_prompt: list[str],
    max_context: int = 128,
    reserved_output: int = 32,
) -> None:
    """Demonstrate what breaks when input + output exceeds max_context."""
    full_input = system_prompt + history_tokens + user_prompt
    total_needed = len(full_input) + reserved_output
    print(f"\nInput tokens={len(full_input)}, Reserved output={reserved_output}, Limit={max_context}")
    if total_needed <= max_context:
        print(f"  [OK] Fits cleanly ({total_needed}/{max_context} tokens used).")
        return

    overflow = total_needed - max_context
    print(f"  [OVERFLOW] Exceeded by {overflow} tokens ({total_needed}/{max_context})!")
    print("  1) Strict API mode   -> ContextLengthExceededError (HTTP 400)")
    kept = full_input[-(max_context - reserved_output) :]
    lost_system = any(tok not in kept for tok in system_prompt)
    print(
        f"  2) Truncation mode   -> Kept last {len(kept)} input tokens; "
        f"system prompt lost={lost_system}"
    )


def main() -> None:
    """Run nearest-word lookup and context overflow simulation."""
    print("=== Part 1: Nearest Words for 5 Sample Words ===")
    for word in TARGET_WORDS:
        neighbors = ", ".join(f"{w} ({score:.4f})" for w, score in nearest_words(word))
        print(f"- {word:<8} -> {neighbors}")

    print("\n=== Part 2: Context Window Overflow Simulation ===")
    sys_toks = [f"SYS_{i}" for i in range(15)]
    usr_toks = [f"USR_{i}" for i in range(15)]

    simulate_context_window(sys_toks, [f"H_{i}" for i in range(28)], usr_toks)
    simulate_context_window(sys_toks, [f"H_{i}" for i in range(100)], usr_toks)


if __name__ == "__main__":
    main()

"""Day 15: Compare Temperature (0.0, 0.7, 1.5), Top-K, and Top-P on the same prompt."""

from __future__ import annotations

import math
import random

CANDIDATES: list[tuple[str, float]] = [
    ("Build daily AI mastery, one focused day at a time.", 4.0),
    ("Master GenAI in 90 minutes a day with real projects.", 3.2),
    ("Ship production LLM apps through consistent daily builds.", 2.5),
    ("Rocket-fuel your neural curiosity before breakfast.", 1.4),
    ("Dream in tokens, wake up with deployed intelligence.", 0.8),
]


def softmax_with_temperature(logits: list[float], temperature: float) -> list[float]:
    """Convert logits to probabilities using temperature scaling."""
    if temperature <= 0.0:
        best_idx = max(range(len(logits)), key=lambda i: logits[i])
        return [1.0 if i == best_idx else 0.0 for i in range(len(logits))]
    scaled = [z / temperature for z in logits]
    m = max(scaled)
    exps = [math.exp(s - m) for s in scaled]
    total = sum(exps)
    return [e / total for e in exps]


def filter_top_k_top_p(
    items: list[tuple[str, float]], top_k: int = 5, top_p: float = 0.95
) -> list[tuple[str, float]]:
    """Apply Top-K then Top-P (nucleus) filtering and re-normalize."""
    ranked = sorted(items, key=lambda x: x[1], reverse=True)[:top_k]
    kept: list[tuple[str, float]] = []
    cum = 0.0
    for text, prob in ranked:
        kept.append((text, prob))
        cum += prob
        if cum >= top_p:
            break
    total = sum(p for _, p in kept)
    return [(t, p / total) for t, p in kept]


def sample_once(filtered: list[tuple[str, float]], rng: random.Random) -> str:
    """Sample one candidate proportionally to its probability."""
    r = rng.random()
    cum = 0.0
    for text, prob in filtered:
        cum += prob
        if r <= cum:
            return text
    return filtered[-1][0]


def main() -> None:
    """Run the 3-temperature comparison experiment on the same prompt."""
    rng = random.Random(42)
    prompt = "Write a 1-line tagline for an AI study tracker:"
    logits = [score for _, score in CANDIDATES]

    print("=== Day 15: Same Prompt, 3 Temperatures Experiment ===")
    print(f"Prompt: {prompt!r}\n")

    for temp in (0.0, 0.7, 1.5):
        probs = softmax_with_temperature(logits, temp)
        paired = [(CANDIDATES[i][0], probs[i]) for i in range(len(CANDIDATES))]
        filtered = filter_top_k_top_p(paired, top_k=5, top_p=0.95)
        mode = "Deterministic" if temp == 0.0 else "Non-Deterministic"
        print(f"--- Temperature = {temp} ({mode}) ---")
        print("  Probabilities:", ", ".join(f"{p*100:.1f}%" for _, p in paired))
        for run in range(1, 4):
            chosen = sample_once(filtered, rng)
            print(f"  Run {run}: {chosen}")
        print()


if __name__ == "__main__":
    main()

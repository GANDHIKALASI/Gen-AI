"""Day 11: Scaled Dot-Product Self-Attention intuition demo (zero dependencies)."""

from __future__ import annotations

import math

TOKENS = ["The", "animal", "didn't", "cross", "street", "because", "it", "tired"]

# 3D intuitive Key vectors: [living_subject, action_or_object, state_modifier]
KEYS: dict[str, list[float]] = {
    "The": [0.10, 0.10, 0.10],
    "animal": [2.20, 0.20, 0.40],
    "didn't": [0.20, 0.90, 0.30],
    "cross": [0.30, 1.30, 0.20],
    "street": [0.15, 1.10, 0.15],
    "because": [0.25, 0.40, 0.35],
    "it": [0.80, 0.30, 0.30],
    "tired": [0.75, 0.20, 1.20],
}

# Query for token "it" looking for a living subject
QUERY_IT = [2.10, 0.10, 0.40]


def dot(a: list[float], b: list[float]) -> float:
    """Compute dot product of two equal-length vectors."""
    return sum(x * y for x, y in zip(a, b))


def softmax(scores: list[float]) -> list[float]:
    """Convert raw scores into probabilities summing to 1.0."""
    m = max(scores)
    exps = [math.exp(s - m) for s in scores]
    total = sum(exps)
    return [e / total for e in exps]


def main() -> None:
    """Compute and print attention weights for 'it' across the sentence."""
    d_k = len(QUERY_IT)
    scale = math.sqrt(d_k)
    raw_scores = [dot(QUERY_IT, KEYS[tok]) / scale for tok in TOKENS]
    weights = softmax(raw_scores)

    print("=== Day 11: Self-Attention Weights for Query 'it' ===")
    print('Sentence: "The animal didn\'t cross the street because it was too tired."')
    print(f"Scaling factor: sqrt({d_k}) = {scale:.4f}\n")

    ranked = sorted(zip(TOKENS, raw_scores, weights), key=lambda x: x[2], reverse=True)
    for tok, score, weight in ranked:
        bar = "#" * int(round(weight * 30))
        print(f"  {tok:<8} | raw={score:5.2f} | weight={weight * 100:5.1f}% | {bar}")

    top_tok, _, top_w = ranked[0]
    print(f"\nTop attended token for 'it': '{top_tok}' ({top_w * 100:.1f}%)")


if __name__ == "__main__":
    main()

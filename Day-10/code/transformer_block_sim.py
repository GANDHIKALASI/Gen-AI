"""Day 10: High-level Transformer block shape & data-flow simulator."""

from __future__ import annotations

import math


def layer_norm(vec: list[float], eps: float = 1e-6) -> list[float]:
    """Normalize a 1D vector to zero mean and unit variance."""
    mean = sum(vec) / len(vec)
    var = sum((x - mean) ** 2 for x in vec) / len(vec)
    denom = math.sqrt(var + eps)
    return [(x - mean) / denom for x in vec]


def softmax(logits: list[float]) -> list[float]:
    """Convert raw logits into probabilities summing to 1.0."""
    max_val = max(logits)
    exps = [math.exp(x - max_val) for x in logits]
    total = sum(exps)
    return [e / total for e in exps]


def positional_encoding(seq_len: int, d_model: int) -> list[list[float]]:
    """Compute sinusoidal positional encodings for (seq_len, d_model)."""
    pe: list[list[float]] = []
    for pos in range(seq_len):
        row: list[float] = []
        for i in range(d_model):
            angle = pos / (10000 ** ((2 * (i // 2)) / d_model))
            row.append(math.sin(angle) if i % 2 == 0 else math.cos(angle))
        pe.append(row)
    return pe


def main() -> None:
    """Trace tensor shapes and values through one Transformer block."""
    tokens = ["Transformers", "use", "self", "attention"]
    seq_len = len(tokens)
    d_model = 4
    n_heads = 2
    d_ff = d_model * 4
    vocab = ["<pad>", "effectively", "for", "models"]

    print("=== Day 10: Transformer Block High-Level Trace ===")
    print(f"Input tokens (seq_len={seq_len}): {tokens}")
    print(f"Config: d_model={d_model}, n_heads={n_heads}, d_ff={d_ff}, vocab={len(vocab)}")

    # 1. Token embeddings + Positional Encoding
    token_emb = [
        [0.40, 0.20, 0.10, 0.30],
        [0.10, 0.50, 0.20, 0.10],
        [0.30, 0.10, 0.60, 0.20],
        [0.25, 0.35, 0.45, 0.55],
    ]
    pe = positional_encoding(seq_len, d_model)
    x = [[a + b for a, b in zip(row_e, row_p)] for row_e, row_p in zip(token_emb, pe)]
    print(f"\n[1] Embedding + PosEnc shape : ({len(x)}, {len(x[0])})")

    # 2. Multi-Head Self-Attention (conceptual residual + norm)
    attn_out = [[v * 0.85 for v in row] for row in x]
    x_after_attn = [layer_norm([a + b for a, b in zip(r_in, r_att)]) for r_in, r_att in zip(x, attn_out)]
    print(f"[2] After Self-Attn + Norm   : ({len(x_after_attn)}, {len(x_after_attn[0])})")

    # 3. Feed-Forward Network (d_model -> 4*d_model -> d_model) + Residual + Norm
    ffn_out = [[max(0.0, v) * 0.5 for v in row] for row in x_after_attn]
    x_after_ffn = [
        layer_norm([a + b for a, b in zip(r_in, r_ffn)])
        for r_in, r_ffn in zip(x_after_attn, ffn_out)
    ]
    print(f"[3] After FFN + Norm         : ({len(x_after_ffn)}, {len(x_after_ffn[0])})")

    # 4. Linear + Softmax on final token to predict next token
    last_hidden = x_after_ffn[-1]
    logits = [sum(last_hidden[i] * (i + 1) * 0.3 for i in range(d_model)) + bias for bias in (0.1, 1.4, 0.8, 0.5)]
    probs = softmax(logits)
    best_idx = max(range(len(probs)), key=lambda i: probs[i])
    print(f"[4] Next-Token Probabilities : {[round(p, 4) for p in probs]}")
    print(f"    Predicted Next Token     : '{vocab[best_idx]}' (p={probs[best_idx]:.4f})")


if __name__ == "__main__":
    main()

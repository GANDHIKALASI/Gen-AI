"""Day 12: Tiny params vs weights example + LLM VRAM calculator."""

from __future__ import annotations


def count_linear_params(in_features: int, out_features: int, bias: bool = True) -> tuple[int, int, int]:
    """Return (weights, biases, total_params) for a linear layer."""
    weights = in_features * out_features
    biases = out_features if bias else 0
    return weights, biases, weights + biases


def estimate_vram_gb(params_billions: float, bytes_per_param: float) -> float:
    """Estimate weight-only VRAM in GB."""
    return params_billions * bytes_per_param


def main() -> None:
    """Demonstrate tiny neuron/MLP parameter counting and LLM VRAM sizing."""
    print("=== Part 1: Tiny House-Price Neuron (2 inputs -> 1 output) ===")
    sqft, bedrooms = 1200, 3
    w1, w2, b = 0.05, 8.0, 5.0
    price = (w1 * sqft) + (w2 * bedrooms) + b
    w, bi, tot = count_linear_params(2, 1)
    print(f"Formula : price = ({w1} * {sqft}) + ({w2} * {bedrooms}) + {b} = {price:.1f} lakhs")
    print(f"Counts  : weights={w}, biases={bi}, total_parameters={tot}")

    print("\n=== Part 2: Tiny 2-Layer MLP (4 -> 8 -> 2) ===")
    l1 = count_linear_params(4, 8)
    l2 = count_linear_params(8, 2)
    print(f"Layer 1 (4->8) : weights={l1[0]}, biases={l1[1]}, params={l1[2]}")
    print(f"Layer 2 (8->2) : weights={l2[0]}, biases={l2[1]}, params={l2[2]}")
    print(f"Total MLP      : weights={l1[0]+l2[0]}, biases={l1[1]+l2[1]}, params={l1[2]+l2[2]}")

    print("\n=== Part 3: LLM Weight Memory (VRAM) Estimator ===")
    for name, params_b in [("Phi-3 (3.8B)", 3.8), ("Llama-3 (8B)", 8.0), ("Llama-3 (70B)", 70.0)]:
        fp32 = estimate_vram_gb(params_b, 4.0)
        fp16 = estimate_vram_gb(params_b, 2.0)
        int4 = estimate_vram_gb(params_b, 0.5)
        print(f"- {name:<14} | FP32: {fp32:5.1f} GB | FP16: {fp16:5.1f} GB | INT4: {int4:4.1f} GB")


if __name__ == "__main__":
    main()

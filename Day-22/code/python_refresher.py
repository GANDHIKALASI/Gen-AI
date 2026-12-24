"""Day 22: 5 quick Python refresher exercises tailored for GenAI engineering."""

from __future__ import annotations


def exercise_1_token_budget() -> None:
    """Exercise 1: Variables & types — check if prompt fits token budget."""
    model_name: str = "gemini-2.5-flash"
    input_tokens: int = 1200
    max_budget: int = 4096
    price_per_1k: float = 0.00015
    within_budget: bool = input_tokens <= max_budget
    cost = (input_tokens / 1000) * price_per_1k
    print(f"[1] Model={model_name} | within_budget={within_budget} | est_cost=${cost:.6f}")


def exercise_2_model_router(complexity: str) -> str:
    """Exercise 2: Conditions (if/elif/else) — route task to right model tier."""
    if complexity == "low":
        return "gemini-2.5-flash"
    elif complexity == "medium":
        return "claude-sonnet"
    else:
        return "o3-reasoning"


def exercise_3_batch_prompts() -> None:
    """Exercise 3: for loop — format a batch of user topics."""
    topics = ["Tokenization", "Embeddings", "RAG"]
    print("[3] Batch prompts:")
    for idx, topic in enumerate(topics, start=1):
        print(f"    {idx}. Explain {topic} in 2 crisp sentences.")


def exercise_4_retry_loop() -> None:
    """Exercise 4: while loop — retry transient API failure up to max_retries."""
    attempts = 0
    max_retries = 3
    succeeded = False
    while attempts < max_retries and not succeeded:
        attempts += 1
        if attempts == 3:
            succeeded = True
            print(f"[4] API call succeeded on attempt {attempts}/{max_retries}")
        else:
            print(f"[4] Attempt {attempts} hit 429 rate-limit -> retrying...")


def exercise_5_usage_accumulator() -> None:
    """Exercise 5: Loop + aggregation — compute total tokens across turns."""
    turns = [(120, 45), (340, 110), (200, 85)]
    total_in = 0
    total_out = 0
    for inp, out in turns:
        total_in += inp
        total_out += out
    print(f"[5] Total across {len(turns)} turns: input={total_in}, output={total_out}, sum={total_in + total_out}")


def main() -> None:
    """Run all 5 Day 22 Python refresher exercises."""
    print("=== Day 22: 5 Quick Python Exercises for GenAI ===")
    exercise_1_token_budget()
    print(f"[2] Route('low')={exercise_2_model_router('low')}, Route('high')={exercise_2_model_router('high')}")
    exercise_3_batch_prompts()
    exercise_4_retry_loop()
    exercise_5_usage_accumulator()


if __name__ == "__main__":
    main()

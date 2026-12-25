"""Day 23: Entry point demonstrating modular imports, OOP, and error handling."""

from __future__ import annotations

from genai_pkg import (
    BudgetExceededError,
    EmptyPromptError,
    LLMClient,
    UnsupportedModelError,
)


def main() -> None:
    """Exercise valid LLMClient calls and graceful exception handling."""
    print("=== Day 23: Modular Package + OOP + Exception Handling ===")

    # 1. Unsupported model error handling
    try:
        LLMClient(model="unknown-model-x")
    except UnsupportedModelError as exc:
        print(f"[Caught UnsupportedModelError] {exc}")

    # 2. Valid calls + EmptyPromptError + BudgetExceededError
    client = LLMClient(model="gemini-2.5-flash", max_budget_tokens=45)
    prompts = [
        "Explain Python modules simply",
        "   ",
        "Explain OOP classes in 1 line",
        "This extra prompt will exceed the 45-token budget limit",
    ]

    for idx, prompt in enumerate(prompts, start=1):
        try:
            reply = client.ask(prompt)
            print(f"[Call {idx} OK] {reply}")
        except (EmptyPromptError, BudgetExceededError) as exc:
            print(f"[Call {idx} Handled Error] {type(exc).__name__}: {exc}")

    print("\n=== Final Client State ===")
    print("Usage dict   :", client.usage)
    print("Token tuples :", client.token_turns)
    print("History len  :", len(client.history), "messages")


if __name__ == "__main__":
    main()

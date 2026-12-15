"""Day 13: Decision helper for Prompting vs. RAG vs. Fine-Tuning vs. Pre-Training."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class UseCase:
    """Represents a GenAI engineering requirement."""

    title: str
    needs_private_live_facts: bool
    needs_strict_style_or_small_model: bool
    is_new_modality_trillion_tokens: bool


def recommend_strategy(case: UseCase) -> str:
    """Recommend the lowest-cost effective training/adaptation strategy."""
    if case.is_new_modality_trillion_tokens:
        return "Pre-Train from Scratch (Rare — massive compute & data)"
    if case.needs_private_live_facts and case.needs_strict_style_or_small_model:
        return "RAG + LoRA Fine-Tuning (Grounded facts + consistent style)"
    if case.needs_private_live_facts:
        return "Prompting + RAG (Retrieve live/private docs at query time)"
    if case.needs_strict_style_or_small_model:
        return "Fine-Tune with SFT / LoRA (Teach format, tone, or distill to 7B)"
    return "Just Prompt (Zero-shot / Few-shot — fastest & cheapest)"


def main() -> None:
    """Evaluate 6 real-world scenarios and print recommendations."""
    cases = [
        UseCase("Summarize meeting transcripts into bullet points", False, False, False),
        UseCase("Answer employee HR questions from updated PDFs", True, False, False),
        UseCase("Generate custom company SQL queries at <200ms on 8B model", False, True, False),
        UseCase("Customer support bot with live order DB + strict brand voice", True, True, False),
        UseCase("Extract invoice fields into JSON using frontier API", False, False, False),
        UseCase("Train a new protein/DNA sequence foundation model", False, False, True),
    ]

    print("=== Day 13: Prompt vs. RAG vs. Fine-Tune vs. Pre-Train ===")
    for idx, case in enumerate(cases, start=1):
        print(f"\n[{idx}] Scenario : {case.title}")
        print(f"    Strategy : {recommend_strategy(case)}")


if __name__ == "__main__":
    main()

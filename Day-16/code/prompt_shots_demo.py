"""Day 16: Bad-to-good prompt rewrites + Zero-Shot, One-Shot, Few-Shot builder."""

from __future__ import annotations

REWRITES: list[tuple[str, str]] = [
    (
        "Explain RAG.",
        "Act as a senior AI engineer. Explain RAG in 3 bullet points for a backend developer, "
        "include 1 concrete example, and keep it under 80 words.",
    ),
    (
        "Fix my Python code.",
        "Review this Python function for edge-case bugs and time complexity. "
        "Return: (1) root cause in 1 line, (2) fixed code block only.",
    ),
    (
        "Write a cold email for AI tool.",
        "Write a 4-sentence B2B cold email to a SaaS CTO pitching an AI log analyzer. "
        "Tone: direct, no buzzwords, end with a 15-min demo question.",
    ),
]

EXAMPLES: list[tuple[str, str]] = [
    ("App crashed twice during checkout and charged me twice!", "Negative | High"),
    ("Love the new dark mode, makes studying at night super easy.", "Positive | Low"),
    ("How do I update my billing email address?", "Neutral | Low"),
]


def build_shot_prompt(ticket: str, num_shots: int) -> str:
    """Construct a zero-shot, one-shot, or few-shot classification prompt."""
    header = "Classify the support ticket as `Sentiment | Priority`.\n"
    shots = ""
    for inp, out in EXAMPLES[:num_shots]:
        shots += f'Ticket: "{inp}"\nLabel: {out}\n'
    return f'{header}{shots}Ticket: "{ticket}"\nLabel:'


def main() -> None:
    """Print the 3 prompt rewrites and compare zero/one/few-shot prompts."""
    print("=== Part 1: 3 Bad Prompts -> Good Prompts ===")
    for idx, (bad, good) in enumerate(REWRITES, start=1):
        print(f"\n[{idx}] BAD : {bad}")
        print(f"    GOOD: {good}")

    test_ticket = "Export button hangs on large PDFs; blocking our weekly report."
    print("\n=== Part 2: Zero-Shot vs One-Shot vs Few-Shot (Same Task) ===")
    for label, shots in [("Zero-Shot", 0), ("One-Shot", 1), ("Few-Shot", 3)]:
        prompt = build_shot_prompt(test_ticket, shots)
        print(f"\n--- {label} ({shots} examples, {len(prompt)} chars) ---")
        print(prompt)


if __name__ == "__main__":
    main()

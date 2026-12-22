"""Day 20: Compare Direct Answer vs. Chain-of-Thought (CoT) on 3 reasoning tasks."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ReasoningTask:
    """A reasoning test case with expected answer and Direct vs. CoT outputs."""

    name: str
    question: str
    expected: str
    direct_answer: str
    cot_trace: str
    cot_answer: str


TASKS: list[ReasoningTask] = [
    ReasoningTask(
        name="Multi-Step Word Math",
        question=(
            "A store has 23 apples, sells 15, receives 2 crates of 12, "
            "then discards 4 spoiled. How many apples are left?"
        ),
        expected="28",
        direct_answer="20",
        cot_trace="Start=23 -> 23-15=8 -> +2*12 (+24)=32 -> 32-4=28",
        cot_answer="28",
    ),
    ReasoningTask(
        name="Logic Ordering Puzzle",
        question=(
            "Riya is taller than Kabir. Kabir is taller than Dev. "
            "Meera is shorter than Dev. Who is the 2nd tallest?"
        ),
        expected="Kabir",
        direct_answer="Dev",
        cot_trace="Order: Riya > Kabir > Dev > Meera -> 1st=Riya, 2nd=Kabir",
        cot_answer="Kabir",
    ),
    ReasoningTask(
        name="Python Range Off-by-One Trace",
        question="What does sum(range(1, 5)) return?",
        expected="10",
        direct_answer="10",
        cot_trace="range(1, 5) yields [1, 2, 3, 4] (5 excluded) -> 1+2+3+4=10",
        cot_answer="10",
    ),
]


def evaluate() -> None:
    """Run and score Direct vs. CoT across all 3 reasoning tasks."""
    direct_hits = 0
    cot_hits = 0

    print("=== Day 20: CoT vs. Direct Answer Evaluation (3 Tasks) ===")
    for idx, task in enumerate(TASKS, start=1):
        d_ok = task.direct_answer == task.expected
        c_ok = task.cot_answer == task.expected
        direct_hits += int(d_ok)
        cot_hits += int(c_ok)

        print(f"\n[{idx}] {task.name}")
        print(f"    Question : {task.question}")
        print(f"    Expected : {task.expected}")
        print(f"    Direct   : {task.direct_answer} -> {'PASS' if d_ok else 'FAIL'}")
        print(f"    CoT Work : {task.cot_trace}")
        print(f"    CoT Ans  : {task.cot_answer} -> {'PASS' if c_ok else 'FAIL'}")

    total = len(TASKS)
    print("\n=== Summary ===")
    print(f"Direct Accuracy : {direct_hits}/{total} ({direct_hits / total * 100:.1f}%)")
    print(f"CoT Accuracy    : {cot_hits}/{total} ({cot_hits / total * 100:.1f}%)")


if __name__ == "__main__":
    evaluate()

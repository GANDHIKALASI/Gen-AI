"""Day 17: Persona system prompt + context grounding improvement evaluator."""

from __future__ import annotations

import json

SYSTEM_PERSONA = (
    "You are a Senior Cloud FinOps Engineer. Diagnose cost anomalies using ONLY "
    "the provided billing metrics. Return: (1) Root Cause, (2) Impact, (3) 1 Concrete Fix. "
    "If data is missing, state what is missing."
)

BILLING_CONTEXT = (
    "Service=EC2-NATGateway | Region=us-east-1 | Delta=+310 GB/week (+$13.95) | "
    "Cause=Batch job downloading S3 artifacts over public NAT instead of S3 Gateway Endpoint."
)


def build_messages(question: str, context: str | None) -> list[dict[str, str]]:
    """Build OpenAI/Chat-style messages array with optional context."""
    user_content = question if not context else f"{question}\n\n<context>\n{context}\n</context>"
    return [
        {"role": "system", "content": SYSTEM_PERSONA},
        {"role": "user", "content": user_content},
    ]


def evaluate_response(has_context: bool) -> dict[str, object]:
    """Simulate and score response quality with vs. without context."""
    if not has_context:
        reply = (
            "1) Possible causes: EC2 instances, RDS, or S3 egress.\n"
            "2) Impact: Unknown without billing breakdown.\n"
            "3) Fix: Check AWS Cost Explorer."
        )
        scores = {"specificity": 2, "groundedness": 2, "actionability": 3}
    else:
        reply = (
            "1) Root Cause: Batch job downloading S3 artifacts through us-east-1 NAT Gateway.\n"
            "2) Impact: +310 GB/week (+$13.95).\n"
            "3) Fix: Attach a free S3 Gateway VPC Endpoint to route S3 traffic privately."
        )
        scores = {"specificity": 10, "groundedness": 10, "actionability": 9}
    return {"reply": reply, "scores": scores, "total": sum(scores.values())}


def main() -> None:
    """Compare No-Context vs. Context-Grounded prompt payloads and scores."""
    question = "Why did our AWS bill jump 42% this week?"
    print("=== Day 17: Persona + Context Grounding Comparison ===\n")

    for label, ctx in [("WITHOUT CONTEXT", None), ("WITH CONTEXT", BILLING_CONTEXT)]:
        msgs = build_messages(question, ctx)
        result = evaluate_response(has_context=bool(ctx))
        print(f"--- {label} ---")
        print("Messages payload:", json.dumps(msgs, indent=2))
        print("Simulated reply:\n" + str(result["reply"]))
        print(f"Quality Score: {result['total']}/30 ({result['scores']})\n")


if __name__ == "__main__":
    main()

"""Day 19: Reusable PromptTemplate with variable validation + 2-step prompt chain."""

from __future__ import annotations

import json
import re


class PromptTemplate:
    """Reusable prompt template with automatic {variable} discovery and validation."""

    def __init__(self, template: str) -> None:
        self.template = template
        self.variables = sorted(set(re.findall(r"\{([a-zA-Z_][a-zA-Z0-9_]*)\}", template)))

    def format(self, **kwargs: str) -> str:
        """Render the template and fail fast if any required variable is missing."""
        missing = [var for var in self.variables if var not in kwargs]
        if missing:
            raise ValueError(f"Missing template variables: {missing}")
        rendered = self.template
        for var in self.variables:
            rendered = rendered.replace(f"{{{var}}}", str(kwargs[var]))
        return rendered


EXTRACT_TEMPLATE = PromptTemplate(
    "<instructions>\n"
    "Extract issue, severity, and eta_hours as JSON.\n"
    "</instructions>\n"
    "<ticket>{ticket_text}</ticket>"
)

REPLY_TEMPLATE = PromptTemplate(
    "<instructions>\n"
    "Write a concise, empathetic support reply using the verified facts below.\n"
    "</instructions>\n"
    "<facts>\n"
    "Customer: {customer_name}\n"
    "Issue: {issue}\n"
    "Severity: {severity}\n"
    "Estimated Fix ETA: {eta_hours} hours\n"
    "</facts>"
)


def simulated_llm_step1(_prompt: str) -> dict[str, str]:
    """Simulate Step 1 LLM returning structured JSON facts."""
    return {
        "issue": "PDF export fails on files larger than 25 MB",
        "severity": "High",
        "eta_hours": "4",
    }


def simulated_llm_step2(customer_name: str, facts: dict[str, str]) -> str:
    """Simulate Step 2 LLM drafting a customer-ready reply from Step 1 JSON."""
    return (
        f"Hi {customer_name},\n\n"
        f"Thanks for reporting this! We confirmed the {facts['severity']}-priority issue "
        f"({facts['issue']}). Our engineering team is deploying a fix and expects it "
        f"resolved within {facts['eta_hours']} hours.\n\nBest,\nSupport Team"
    )


def main() -> None:
    """Run the reusable template + 2-step chain demo."""
    customer = "Aarav"
    ticket = "Hi, whenever I export a PDF over 25MB the button spins forever. Need this today!"

    step1_prompt = EXTRACT_TEMPLATE.format(ticket_text=ticket)
    print("=== Step 1 Prompt (Rendered Template 1) ===\n" + step1_prompt)

    step1_json = simulated_llm_step1(step1_prompt)
    print("\n=== Step 1 Output (Validated JSON) ===\n" + json.dumps(step1_json, indent=2))

    step2_prompt = REPLY_TEMPLATE.format(customer_name=customer, **step1_json)
    print("\n=== Step 2 Prompt (Rendered Template 2) ===\n" + step2_prompt)

    final_reply = simulated_llm_step2(customer, step1_json)
    print("\n=== Step 2 Output (Final Customer Email) ===\n" + final_reply)


if __name__ == "__main__":
    main()

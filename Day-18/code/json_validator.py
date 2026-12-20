"""Day 18: XML-structured prompt builder + JSON output parser & validator."""

from __future__ import annotations

import json
import re

ALLOWED_SENTIMENT = {"Positive", "Neutral", "Negative"}
ALLOWED_PRIORITY = {"Low", "Medium", "High"}
ALLOWED_CATEGORY = {"billing", "bug", "feature"}


def build_xml_prompt(ticket_text: str) -> str:
    """Wrap instructions, schema, and input ticket inside clear XML tags."""
    return (
        "<instructions>\n"
        "Extract ticket metadata. Return ONLY valid JSON matching the schema. No markdown.\n"
        "</instructions>\n"
        "<schema>\n"
        '{"sentiment": "Positive|Neutral|Negative", "priority": "Low|Medium|High", '
        '"category": "billing|bug|feature", "summary": "short string"}\n'
        "</schema>\n"
        f"<ticket>\n{ticket_text}\n</ticket>"
    )


def strip_markdown_fences(raw: str) -> str:
    """Remove optional ```json ... ``` fences from an LLM response."""
    cleaned = raw.strip()
    cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned)
    cleaned = re.sub(r"\s*```$", "", cleaned)
    return cleaned.strip()


def parse_and_validate(raw_response: str) -> dict[str, str]:
    """Parse JSON and validate required keys, types, and enum values."""
    cleaned = strip_markdown_fences(raw_response)
    data = json.loads(cleaned)
    if not isinstance(data, dict):
        raise ValueError("Expected a JSON object")

    required = {"sentiment", "priority", "category", "summary"}
    missing = required - set(data.keys())
    if missing:
        raise ValueError(f"Missing required keys: {sorted(missing)}")

    if data["sentiment"] not in ALLOWED_SENTIMENT:
        raise ValueError(f"Invalid sentiment: {data['sentiment']!r}")
    if data["priority"] not in ALLOWED_PRIORITY:
        raise ValueError(f"Invalid priority: {data['priority']!r}")
    if data["category"] not in ALLOWED_CATEGORY:
        raise ValueError(f"Invalid category: {data['category']!r}")
    if not isinstance(data["summary"], str) or not data["summary"].strip():
        raise ValueError("summary must be a non-empty string")

    return {k: str(data[k]) for k in ("sentiment", "priority", "category", "summary")}


def main() -> None:
    """Demonstrate XML prompt construction and JSON validation on 3 cases."""
    prompt = build_xml_prompt("App crashed at checkout and charged my card twice!")
    print("=== XML-Structured Prompt ===\n" + prompt + "\n")

    test_outputs = [
        (
            "Case 1 (Clean JSON)",
            '{"sentiment": "Negative", "priority": "High", "category": "billing", '
            '"summary": "Duplicate charge after checkout crash."}',
        ),
        (
            "Case 2 (Markdown-fenced JSON)",
            '```json\n{"sentiment": "Negative", "priority": "High", "category": "bug", '
            '"summary": "Checkout crash reported."}\n```',
        ),
        (
            "Case 3 (Invalid Enum -> Triggers Retry)",
            '{"sentiment": "Negative", "priority": "Urgent", "category": "billing", '
            '"summary": "Duplicate charge."}',
        ),
    ]

    print("=== JSON Validation Results ===")
    for label, raw in test_outputs:
        try:
            validated = parse_and_validate(raw)
            print(f"[PASS] {label} -> {validated}")
        except (json.JSONDecodeError, ValueError) as exc:
            print(f"[FAIL] {label} -> {exc} (action: retry with error feedback)")


if __name__ == "__main__":
    main()

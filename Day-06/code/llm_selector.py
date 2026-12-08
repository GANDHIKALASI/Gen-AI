"""Day 06: LLM Family Selector (Llama, Mistral, Qwen, Phi, Grok)."""

from dataclasses import dataclass


@dataclass(frozen=True)
class LLMFamily:
    """Metadata for an LLM family covered in Day 06."""

    name: str
    maker: str
    access: str
    license_type: str
    best_use: str


FAMILIES: list[LLMFamily] = [
    LLMFamily(
        name="Llama",
        maker="Meta",
        access="Open-Weight",
        license_type="Llama Community License",
        best_use="Private RAG, fine-tuning, general self-hosted chatbots",
    ),
    LLMFamily(
        name="Mistral",
        maker="Mistral AI",
        access="Open-Weight + API",
        license_type="Apache 2.0 (7B/8x7B) / Commercial API",
        best_use="Low-latency MoE serving, EU compliance, Codestral",
    ),
    LLMFamily(
        name="Qwen",
        maker="Alibaba",
        access="Open-Weight",
        license_type="Apache 2.0 (most variants)",
        best_use="Coding (Qwen-Coder), math, multilingual enterprise apps",
    ),
    LLMFamily(
        name="Phi",
        maker="Microsoft",
        access="Open-Weight",
        license_type="MIT",
        best_use="On-device / laptop / edge AI with small VRAM footprint",
    ),
    LLMFamily(
        name="Grok",
        maker="xAI",
        access="API-Only",
        license_type="Proprietary API",
        best_use="Real-time X/web context & fast API chat workflows",
    ),
]


def recommend_family(scenario: str) -> str:
    """Return the recommended LLM family for a given engineering scenario."""
    key = scenario.lower()
    if "realtime" in key or "social" in key or "news" in key:
        return "Grok (API-Only)"
    if "edge" in key or "laptop" in key or "mobile" in key:
        return "Phi (Open-Weight, MIT)"
    if "code" in key or "math" in key:
        return "Qwen / Qwen-Coder (Open-Weight, Apache 2.0)"
    if "moe" in key or "eu" in key or "latency" in key:
        return "Mistral / Mixtral (Open-Weight + API)"
    return "Llama (Open-Weight, Default Ecosystem Choice)"


def main() -> None:
    """Print the 5-family summary and scenario recommendations."""
    print("=== Day 06: LLM Families Summary ===")
    for fam in FAMILIES:
        print(f"- {fam.name} ({fam.maker}) | {fam.access} | {fam.license_type}")
        print(f"  Best use: {fam.best_use}")

    scenarios = [
        "Offline laptop assistant on edge hardware",
        "Self-hosted coding & math copilot",
        "Private enterprise RAG chatbot",
        "Low-latency MoE API in Europe",
        "Realtime social & news trend tracker",
    ]
    print("\n=== Scenario Recommendations ===")
    for s in scenarios:
        print(f"* {s} -> {recommend_family(s)}")


if __name__ == "__main__":
    main()

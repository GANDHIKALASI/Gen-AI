"""Day 08: Tokenize 5 sentences and count tokens (tiktoken or subword fallback)."""

from __future__ import annotations

import re

SAMPLE_SENTENCES: list[str] = [
    "Hello world!",
    "Generative AI predicts the next token.",
    "def add(a, b): return a + b",
    'Tokenization splits "unbelievable" into subwords.',
    "API cost = input_tokens + output_tokens 🚀",
]


def tokenize_subword_fallback(text: str) -> list[str]:
    """Approximate BPE-style subword tokenization when tiktoken is unavailable."""
    raw_chunks = re.findall(r"\s*[A-Za-z]+|\s*\d+|\s*[^\sA-Za-z0-9]", text)
    tokens: list[str] = []
    for chunk in raw_chunks:
        stripped = chunk.lstrip()
        if len(stripped) > 6 and stripped.isalpha():
            prefix = chunk[: len(chunk) - len(stripped)]
            for idx in range(0, len(stripped), 4):
                part = stripped[idx : idx + 4]
                tokens.append((prefix + part) if idx == 0 else part)
        else:
            tokens.append(chunk)
    return tokens


def count_tokens(text: str) -> tuple[str, list[str | int]]:
    """Return (engine_name, token_list) using tiktoken if installed, else fallback."""
    try:
        import tiktoken  # type: ignore[import-not-found]

        enc = tiktoken.get_encoding("cl100k_base")
        return "tiktoken (cl100k_base)", enc.encode(text)
    except ImportError:
        return "subword-fallback", tokenize_subword_fallback(text)


def main() -> None:
    """Tokenize all 5 sample sentences and print a summary report."""
    print("=== Day 08: 5-Sentence Tokenization Report ===")
    for idx, sentence in enumerate(SAMPLE_SENTENCES, start=1):
        engine, tokens = count_tokens(sentence)
        words = len(sentence.split())
        chars = len(sentence)
        print(f"\n[{idx}] Sentence : {sentence}")
        print(f"    Engine   : {engine}")
        print(f"    Stats    : {len(tokens)} tokens | {words} words | {chars} chars")
        print(f"    Tokens   : {tokens}")


if __name__ == "__main__":
    main()

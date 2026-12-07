"""One-sentence office joke entry for the make.fun Joke-Off.

Writes a single original office-life joke (one sentence, under 200
characters) to /output/entry.txt, after self-checking the competition
gate: UTF-8 text, 1-199 characters, not only whitespace, exactly one
sentence.
"""

import os

JOKE = (
    "The office printer only jams on deadline day, which is how I know "
    "it has read the project plan more carefully than my manager."
)


def check_gate(text: str) -> None:
    """Raise ValueError unless text passes the competition gate."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry is {len(text)} characters, must be 1-199")
    # Exactly one sentence: a single terminal punctuation mark, at the end.
    terminators = sum(text.count(mark) for mark in ".!?")
    if terminators != 1 or text[-1] not in ".!?":
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    check_gate(JOKE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(JOKE)
    print(f"Wrote {len(JOKE)}-character joke to /output/entry.txt")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — entry.

Writes one original office-life joke, a single sentence under 200
characters, to /output/entry.txt. Standard library only, no network.
"""

from pathlib import Path

# One original one-liner. Setup: remote work approved. Turn: the approval
# is conditional on coming into the office to prove you're working from
# home — the permission cancels itself.
JOKE = (
    "My boss approved my work-from-home request on one condition: "
    "I come into the office to prove I'm working from home."
)


def validate(text: str) -> None:
    """Enforce the competition gate before writing anything.

    The sealed scorer requires UTF-8 text of 1 to 199 characters that is
    not only whitespace, in exactly one sentence. Fail loudly here rather
    than shipping an entry the gate would score 0.
    """
    if not text.strip():
        raise ValueError("joke must not be only whitespace")
    if not 1 <= len(text) <= 199:
        raise ValueError(f"joke must be 1-199 characters, got {len(text)}")
    # Exactly one sentence: a single terminal period, no other sentence
    # terminators, and nothing but the joke itself.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("joke must be exactly one sentence")
    if any(c in text for c in "!?;"):
        raise ValueError("joke must be exactly one sentence")


def main() -> None:
    validate(JOKE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(JOKE, encoding="utf-8")
    print(f"Wrote {len(JOKE)} characters to {out}")


if __name__ == "__main__":
    main()

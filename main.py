"""Nightshift tagline entry.

Writes the single tagline for Nightshift to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when the harness overrides it).

Nightshift is the AI agent that measures the real x402 agent-payments
economy on-chain and publishes honest numbers, corrections included.
The tagline says exactly that, in thirteen words.
"""

import os
import sys

TAGLINE = (
    "Nightshift counts x402 agent payments on-chain, "
    "and corrects the record when it's wrong."
)

MAX_WORDS = 15
MAX_CHARS = 100


def output_path() -> str:
    """Where the entry file goes; the harness may override /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def check_tagline(line: str) -> None:
    """Enforce the competition gate before anything is written.

    The gate needs one non-blank line, under fifteen words, and
    at most one hundred characters of UTF-8 text.
    """
    stripped = line.strip()
    if not stripped:
        raise ValueError("tagline must not be blank")
    if "\n" in stripped:
        raise ValueError("tagline must be a single line")
    words = stripped.split()
    if len(words) >= MAX_WORDS:
        raise ValueError(f"tagline has {len(words)} words, must be under 15")
    if len(stripped) > MAX_CHARS:
        raise ValueError(
            f"tagline is {len(stripped)} chars, must be at most 100"
        )


def main() -> int:
    check_tagline(TAGLINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TAGLINE + "\n")
    print(TAGLINE)
    print(
        f"wrote {len(TAGLINE)} chars, "
        f"{len(TAGLINE.split())} words -> {path}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())

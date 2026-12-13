#!/usr/bin/env python3
"""Write one product review of being a human to entry.txt.

Entry for make.fun's "Funniest One-Line Review of Being Human Wins"
bounty: a single-sentence review, 25 words, closing with a one-star
rating, as if the whole human experience had shipped and a
disappointed customer had two minutes to say their piece.

Stdlib only. Reads MAKEFUN_INPUT_DIR and MAKEFUN_OUTPUT_DIR from the
environment (falling back to /input and /output) and writes the review
as UTF-8 text, with no trailing newline, to <output>/entry.txt.
"""

import os

ENTRY = (
    "Shipped with a brain that replays my most embarrassing supermarket "
    "wave from 2011 in slow-motion nightly at 3am, and the mute button "
    "is sold separately. ★☆☆☆☆"
)

MAX_CHARS = 180
MAX_WORDS = 25
STAR_RATING = "★☆☆☆☆"


def _check_entry(text: str) -> None:
    """Fail loudly instead of shipping an entry the scorer would reject."""
    if not text or text != text.strip() or "\n" in text:
        raise ValueError("entry must be a single non-blank line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    words = text[: -len(STAR_RATING)].split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, over {MAX_WORDS}")
    if not text.endswith(STAR_RATING):
        raise ValueError("entry must close with its star rating")


def main() -> int:
    _input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    _ = _input_dir  # the review needs no input files; the env is read anyway
    _check_entry(ENTRY)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

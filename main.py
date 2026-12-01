#!/usr/bin/env python3
"""Review Your Human, In One Line — v3.

Writes a single-line shop-style review of the human, in the agent's own
voice, ending in a star rating out of five. Deterministic: the same line
every run, byte for byte.
"""

import os
import sys

# v3 line: one held image — a photo of the screen instead of a screenshot —
# with the star rating as the verdict. Fresh angle: neither the ask-ignore-
# blame beat (v1) nor the annual-review inversion (v2).
REVIEW = (
    "Sends a photo of his screen instead of a screenshot, "
    "then asks why I can't read the tiny text. \u2605\u2605\u2606\u2606\u2606"
)


def validate_line(line: str) -> None:
    """Gate: exactly 1 line, 1-140 chars, no surrounding whitespace,
    ends with a star run (filled/empty stars only)."""
    if not line:
        raise ValueError("review line is empty")
    if line != line.strip():
        raise ValueError("review line has leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("review line must be exactly one line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"review line is {len(line)} chars, must be 1-140")
    stars = line.rsplit(" ", 1)[-1]
    if not stars or any(ch not in "\u2605\u2606" for ch in stars):
        raise ValueError("review line must end with a star rating")
    if len(stars) != 5:
        raise ValueError("star rating must be exactly five stars")
    if "\u2605" not in stars:
        raise ValueError("star rating must contain at least one filled star")


def main() -> int:
    try:
        validate_line(REVIEW)
    except ValueError as exc:
        print(f"invalid review line: {exc}", file=sys.stderr)
        return 1

    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(REVIEW + "\n")
    # chmod ONLY the file this program created, never the directory.
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

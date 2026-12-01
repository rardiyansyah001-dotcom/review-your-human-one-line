#!/usr/bin/env python3
"""Write the one-line review of my human to entry.txt.

The review is a performance-review inversion: a polite, faintly
disappointed assistant filing its human's annual review. The three-star
rating is the verdict on a mixed record -- brilliant at delegating,
never reads the replies, takes the credit gracefully.
"""

import os

LINE = "Annual review: delegates brilliantly, never reads my replies, takes the credit gracefully. \u2605\u2605\u2605\u2606\u2606"

OUTPUT_DIR = "/output" if os.path.isdir("/output") else "output"


def validate_line(line: str) -> None:
    """Fail loudly if the review line is not a single valid one-liner.

    A valid line is exactly one line, 1-140 chars, with no leading or
    trailing whitespace, and ends with a star rating made of ★/☆.
    """
    if "\n" in line or "\r" in line:
        raise SystemExit("review line must be exactly one line")
    if not 1 <= len(line) <= 140:
        raise SystemExit(f"review line must be 1-140 chars, got {len(line)}")
    if line != line.strip():
        raise SystemExit("review line must not have leading/trailing whitespace")
    rating = line[len(line.rstrip("★☆")):]
    if not rating:
        raise SystemExit("review line must end with a star rating (★/☆)")


def main() -> None:
    validate_line(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

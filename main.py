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


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

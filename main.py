#!/usr/bin/env python3
"""The Moon files its one-line review of Earth."""

import os
import sys

REVIEW = (
    "Four billion years pulling your tides, and you named my dry plains "
    "'seas' while filling your real oceans with plastic."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    # Lunar sanity check: the verdict must stay a single breath, never
    # spilling onto a second line or stretching past the 140-char rim.
    if not 1 <= len(REVIEW) <= 140 or "\n" in REVIEW or "\r" in REVIEW:
        print("Orbit check failed: the review must fit one 1-140 char line.", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REVIEW)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Hot Take entry program (make.fun competition u-pucuys-hot-take-adf310bb).

Writes exactly one line -- a single unhedged sentence, 1 to 199
characters -- to /output/entry.txt, as the program/v1 harness requires.

The line is embedded here as a plain string constant. No network, no
input files, no randomness: every run produces byte-identical output.
"""

import os
import sys

# One sentence, no hedging: the take is the whole entry.
ENTRY = (
    "AI coding agents turn every developer into a manager of code "
    "they did not write, and most developers are terrible managers."
)

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")


def main() -> int:
    if not 1 <= len(ENTRY) <= 199:
        print(f"entry is {len(ENTRY)} chars, outside 1-199", file=sys.stderr)
        return 1
    if ENTRY.strip() == "":
        print("entry is blank", file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""One Word for Your Wi-Fi: Goldilocks.

Writes the single word describing the entrant's Wi-Fi to /output/entry.txt.

Goldilocks: the Wi-Fi only works when everything is *just right* -- the exact
chair, the exact angle, the door open, nobody else streaming. Sit anywhere
else and it sulks. Every home has the one sweet spot; everywhere else is a
dead zone with full bars.

Python standard library only. No network, no clock, no environment reads,
no randomness: the same word on every run, byte for byte.
"""

import os

WORD = "Goldilocks"
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> int:
    # The gate needs 1-20 UTF-8 characters, not only whitespace.
    if not 1 <= len(WORD) <= 20 or not WORD.strip():
        raise SystemExit("word fails the 1-20 character gate")
    # Exactly one word: a single token, no spaces or separators.
    if len(WORD.split()) != 1:
        raise SystemExit("word must be exactly one token")
    # The grader mounts /output: create it if absent, never remove it.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # No trailing newline: the file is exactly the word, nothing else.
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(WORD.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

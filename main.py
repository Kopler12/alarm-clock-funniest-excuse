#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

Writes the clock's own one-line excuse to /output/entry.txt.
Deterministic, no network, reads nothing outside the repo.

Contract (the competition gate): /output/entry.txt must be UTF-8 text of
1 to 100 characters, a single line, not only whitespace. The excuse below
is 78 characters, spoken by the clock itself: it did ring, nine times,
and its owner snoozed it so often it filed for early retirement.
"""

import os

ENTRY = "I did ring \u2014 nine times. You snoozed me so often I filed for early retirement."


def main() -> None:
    # Gate: exactly one line, 1-100 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 100, "entry must be 1-100 characters"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be a single non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

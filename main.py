#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

Writes the clock's own one-line excuse to /output/entry.txt.
Deterministic, no network, reads nothing outside the repo.
"""

import os

ENTRY = "I did ring \u2014 nine times. You snoozed me so often I filed for early retirement."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

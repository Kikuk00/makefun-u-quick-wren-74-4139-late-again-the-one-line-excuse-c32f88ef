#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes the funniest single excuse for arriving late to /output/entry.txt.
Standard library only.
"""

import os

ENTRY = "Sorry I'm late \u2014 a swan was sitting on my car and I wasn't about to argue with a swan."


def main() -> None:
    # Gate check, mirroring the scorer: 1-140 chars, not only whitespace,
    # and exactly one sentence (one terminal period, no newline).
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip() == ENTRY and ENTRY.count(".") == 1
    assert ENTRY.endswith(".")
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()

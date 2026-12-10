#!/usr/bin/env python3
"""Entry for "Phone Dies at 1%: One-Line Joke Contest".

Writes exactly one line (at most 140 characters) to /output/entry.txt:
a funny line about the moment a phone hits 1% and dies.
Standard library only, no network, reads nothing.
"""

import os

MAX_CHARS = 140  # the sealed scorer's limit for this bounty

LINE = "My phone at 1% is the bravest thing I own — it types my goodbye text one letter per second, then dies mid-sentence."

assert "\n" not in LINE and LINE.strip(), "entry must be one non-blank line"
assert 1 <= len(LINE) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} characters"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

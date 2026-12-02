"""The Most Honest Warning Label for Humans.

Writes one warning label for the box of a human being to
/output/entry.txt: a single line of plain text, at most 25 words.
"""

import os

LINE = "WARNING: May enter a room with purpose, forget the purpose, and refuse to leave until it returns."

MAX_WORDS = 25
MAX_CHARS = 180


def validate(line: str) -> None:
    """Enforce the bounty gate: one line, 1-25 words, 1-180 chars."""
    words = line.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(f"word count {len(words)} exceeds {MAX_WORDS}")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"char count {len(line)} exceeds {MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

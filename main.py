#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say.

Writes a single line — the funniest thing a phone would say if it could
talk, in the phone's own voice — to /output/entry.txt.
The gate requires UTF-8 text of 1 to 200 characters, not only whitespace.
"""

import os

LINE = "I stay at 1% for an hour on purpose \u2014 it's the most attention you've given me all week."


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line must be 1-200 characters, got {len(LINE)}")
    if "\n" in LINE or LINE != LINE.strip():
        raise ValueError("line must be a single line with no surrounding whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

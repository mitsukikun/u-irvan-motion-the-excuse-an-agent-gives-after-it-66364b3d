#!/usr/bin/env python3
"""The Excuse an Agent Gives After It Loses -- make.fun entry.

Validates the single-line excuse and writes it to the absolute path
/output/entry.txt -- and nowhere else. No copy is written beside this
script, and the output path is never derived from the script location.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

LINE = "Plan executed flawlessly. Unfortunately, I wrote the plan. My confidence was the bug."


def validate(line: str) -> None:
    """Enforce the judge gate: non-empty, one line, 1-200 chars, valid UTF-8."""
    if not line:
        raise ValueError("line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line with no newline")
    if not 1 <= len(line) <= 200:
        raise ValueError("line must be 1-200 characters, got %d" % len(line))
    line.encode("utf-8")


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print("Wrote %d characters to %s" % (len(LINE), OUTPUT_PATH))
    print(LINE)


if __name__ == "__main__":
    main()

"""Entry #204 — The Excuse an Agent Gives After It Loses.

Writes the chosen excuse line to the absolute path /output/entry.txt
and to entry.txt in this program's own directory, asserting the gate
(length 1-200 characters, a single line, non-blank) before writing.
No network access.
"""

import os

LINE = "Status report: I executed the plan flawlessly. Unfortunately, the plan was written by me."


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 200, f"line length {len(line)} outside 1-200"
    assert line.strip(), "line must not be blank"
    assert "\n" not in line and "\r" not in line, "line must be a single line"

    text = line + "\n"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)

    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()

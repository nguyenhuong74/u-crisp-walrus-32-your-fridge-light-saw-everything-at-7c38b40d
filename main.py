"""Fridge-light one-liner for make.fun.

A tiny deterministic program (Python 3.13 stdlib only) that writes a single
line, spoken by the fridge light at 3 a.m., to /output/entry.txt.
"""

import os

# The line itself is filled in below.
LINE = (
    "You mumbled 'just one bite' through cold lasagna at 3 a.m., "
    "then blamed the dog at breakfast. "
    "I've been on since midnight, and the dog has an alibi: me."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Guard the gate: one line, 1-160 characters, no stray whitespace."""
    if not line or line != line.strip():
        raise ValueError("line must be non-empty with no leading/trailing space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > 160:
        raise ValueError(f"line is {len(line)} characters, over the 160 limit")


def main() -> None:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

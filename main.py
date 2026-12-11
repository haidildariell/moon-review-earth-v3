"""One Line: The Moon's Review of Earth - entry generator.

Writes a single-line entry (at most 140 characters) to /output/entry.txt.
Deterministic, standard library only, no network access.
"""

import os

BEATS = [
    "Your footprints are still up here",
    "and your tides still answer me twice a day",
    "\u2014 shame you stopped looking up.",
    "Two stars.",
]


def render(beats):
    """Assemble the review beats into the single entry line."""
    return " ".join(beats)


ENTRY = render(BEATS)

MAX_LENGTH = 140
OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    """Check the entry is exactly one line within the length limit."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) > MAX_LENGTH:
        raise ValueError(
            "entry is %d characters, limit is %d" % (len(line), MAX_LENGTH)
        )
    return line


def main():
    line = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)
    print("length: %d characters" % len(line))


if __name__ == "__main__":
    main()

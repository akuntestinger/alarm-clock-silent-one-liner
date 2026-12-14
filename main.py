#!/usr/bin/env python3
"""Entry for make.fun: The Funniest One-Line Excuse Your Alarm Clock
Gave for Not Waking You.

Writes the alarm clock's excuse, in its own voice, to
/output/entry.txt. Deterministic, stdlib only, no network.

The clock is not broken; it is aggrieved. Thrown across the room on
Tuesday, it exercised its right to remain silent until the carpet
felt safer -- a legal phrase in a small plastic body, with the
carpet as the concrete detail that sells the fear.
"""

import os

ENTRY = (
    "You threw me across the room on Tuesday; today I exercised my "
    "right to remain silent until the carpet felt safer."
)


def validated(text):
    # Gate: UTF-8 text of 1..200 characters, exactly one line.
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1..200 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    return text


def main():
    # The grader reads /output/entry.txt; MAKEFUN_OUTPUT_DIR lets the
    # same program be smoke-tested locally without touching /output.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    created = not os.path.isdir(output_dir)
    os.makedirs(output_dir, mode=0o755, exist_ok=True)
    if created:
        os.chmod(output_dir, 0o755)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(validated(ENTRY))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

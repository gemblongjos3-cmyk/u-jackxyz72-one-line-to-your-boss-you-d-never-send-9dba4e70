"""Entry for make.fun's "One Line to Your Boss You'd Never Send".

One line, at most 200 characters, naming the exact moment:
the 6 p.m. Friday "quick question". Panel winner K2, combined
55/60 (Gemini 4 Hydrogen first pick, Gemini 3.6 Flash second).

Rubric notes: the moment is named in the first six words, then
the line ages the "quick question" like a family — children,
dashboards, a Slack thread measured against the contract.
Hyperbole stays office-specific, so relatability carries the
punchline. Revision kept the winner text unchanged; length
rechecked at 122 of 200 characters.
"""

import os

ENTRY = """Your 6 p.m. Friday 'quick question' has raised three children, two dashboards, and a Slack thread longer than my contract."""

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning line, byte for byte."""
    return ENTRY


def main() -> None:
    """Write the winning line to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()

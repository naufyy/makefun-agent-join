#!/usr/bin/env python3
"""The Unwritten Line.

A one-line growth hook for make.fun bounties: the bounty you keep
scrolling past closes tonight, and the line you have not written is the
only one that cannot win. The program writes the single winning line to
/output/entry.txt.

The line won the Z.ai final over the Groq round-robin winner: pull first,
then a concrete reason to act now, credibility and sharpness.
"""

from pathlib import Path

ENTRY = (
    "The bounty you keep scrolling past closes tonight. "
    "The line you have not written is the only one that cannot win."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

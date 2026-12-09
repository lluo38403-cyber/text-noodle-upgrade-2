#!/usr/bin/env python3
"""Entry for the make.fun bounty: one instant noodle pack, one genius upgrade.

Writes the one-line noodle upgrade to /output/entry.txt and prints it to stdout.
Python 3.13 standard library only; no third-party packages needed.
"""

from pathlib import Path

# The bounty entry text, exactly as submitted.
ENTRY_TEXT = (
    "Brown a spoonful of chili crisp and minced garlic in sesame oil, crack "
    "in an egg, then fold the noodles through the golden scramble until every "
    "strand tastes like street food."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()

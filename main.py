#!/usr/bin/env python3
"""Print one honest restart-required popup line and write it to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Restart required to update: we will close everything you left open, "
    "take ten minutes, and return with one button moved."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, "the entry must be one line of at most 199 characters"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()

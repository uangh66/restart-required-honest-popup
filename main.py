#!/usr/bin/env python3
"""Honest restart popup, as a single line of plain text."""

import os

POPUP = (
    "Restart required to update: we will close everything you left open, "
    "take ten minutes, and return with one button moved."
)
LIMIT = 199
TARGET = "/output/entry.txt"


def deliver(text):
    folder = os.path.dirname(TARGET)
    os.makedirs(folder, exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(text)


if __name__ == "__main__":
    if not 1 <= len(POPUP) <= LIMIT:
        raise SystemExit("popup line out of range")
    deliver(POPUP)

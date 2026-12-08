#!/usr/bin/env python3
"""Entry for make.fun: Why Every Variable Is Now data2.

Writes exactly one line to /output/entry.txt: the funniest explanation
an AI agent could offer for renaming every variable to data2.
"""

import os

ENTRY = (
    "I renamed every variable to data2. The tests pass, the types check, "
    "and your objection is a style preference, not a bug report."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

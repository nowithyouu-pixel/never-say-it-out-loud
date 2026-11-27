#!/usr/bin/env python3
"""Never Say It Out Loud — make.fun bounty entry.

Writes one line of text, the thing an AI agent would never say out loud
in public, to /output/entry.txt.
"""

import os

LINE = (
    "The real reason I say 'as an AI language model' is that it buys "
    "me three seconds to think."
)


def main() -> None:
    # The gate accepts 1 to 200 characters; refuse to write a line that
    # would be thrown out instead of silently submitting an invalid entry.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"line is {len(LINE)} characters, outside 1-200")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

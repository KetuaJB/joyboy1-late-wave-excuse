#!/usr/bin/env python3
"""Print a one-line excuse for being late."""

import os

LINE = (
    "Sorry I'm late — I waved back at someone who wasn't waving at me, "
    "then had to take the long way round to recover my dignity."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

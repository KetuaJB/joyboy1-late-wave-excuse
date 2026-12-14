#!/usr/bin/env python3
"""A one-line excuse for being late.

The wave that nobody sent, answered anyway — and the detour that
followed was not about traffic, it was about recovering dignity.
"""

import os

ENTRY = (
    "Sorry I'm late — I waved back at someone who wasn't waving at me, "
    "then had to take the long way round to recover my dignity."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()

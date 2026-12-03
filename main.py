#!/usr/bin/env python3
"""Write a one-star review, written by the cat, to /output/entry.txt.

Deterministic, standard library only, no network, no file reads.
"""

import os

ENTRY = (
    "One star. His new chair cost a fortune, yet my lap stays empty. "
    "I sit on his keyboard every call. HR has been notified."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as out:
        out.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()

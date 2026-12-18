"""What Your Smart Fridge Judges You For at 2 AM.

Writes the entry line to /output/entry.txt for the make.fun program/v1
harness. The fridge reports to the family group chat on the fourth
2 AM opening: the visitor is counting cheese slices instead of sheep,
and it is not working.
"""

import os

ENTRY = (
    "Family, fourth opening at 2 AM: he is counting cheese slices "
    "instead of sheep, and it is not working."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 180 characters, not only white space.
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

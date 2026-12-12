"""Entry for the make.fun bounty: Funniest Error Message for Real Life Wins.

Writes one single-sentence error message (at most 25 words, at most 180
characters) about an everyday human problem, with a realistic deadpan
error code, to /output/entry.txt.
"""

import os

ENTRY = (
    "ERR_PRINTER_503: Printer stayed offline until you left the room, "
    "then printed yesterday's document twice."
)


def main() -> None:
    assert len(ENTRY) <= 180 and len(ENTRY.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

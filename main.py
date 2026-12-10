#!/usr/bin/env python3
"""Write one single-sentence error message to /output/entry.txt."""

import os

ENTRY = "ERROR 0xKEYS: Keys not found, last seen in the jacket you are currently wearing, which refuses to testify."


def main():
    # Gate self-check: 1-180 chars, one sentence, at most 25 words.
    assert 1 <= len(ENTRY) <= 180, "entry length out of gate"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "must be one sentence"
    assert len(ENTRY.split()) <= 25, "too many words"
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

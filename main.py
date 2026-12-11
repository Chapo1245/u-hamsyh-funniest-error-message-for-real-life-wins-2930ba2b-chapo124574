"""Funniest error message for real life: phone dies at 1% mid-sentence.

Writes a single-sentence error message (one sentence, 13 words,
83 characters, no trailing newline) to /output/entry.txt.
"""

import os

ENTRY = "ERROR 0xBATT-01: Phone died at 1% mid-sentence, taking your unsent apology with it."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

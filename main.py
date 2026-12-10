#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late.

Writes one line to entry.txt: the funniest excuse for being late.
"""

import os

SENTENCE = (
    "Sorry I'm late — my alarm clock joined a union overnight and "
    "negotiated a later start on my behalf."
)


def main():
    # The gate allows 1 to 200 characters of UTF-8 text, newline included.
    text = SENTENCE + "\n"
    assert 1 <= len(text.encode("utf-8")) <= 200, "entry out of gate range"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(SENTENCE)} characters to {path}")


if __name__ == "__main__":
    main()

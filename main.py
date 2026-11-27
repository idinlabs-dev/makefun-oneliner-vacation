"""One Emoji, One Dream Vacation.

Writes exactly one emoji -- a camel crossing the desert dunes at
sunset, the Sahara / Wadi Rum trek -- to /output/entry.txt.
One code point (U+1F42A), 1 character, 4 bytes UTF-8: inside the
competition gate of 1 to 8 characters, no words, no whitespace.
Python 3.13, standard library only.
"""

import os

ENTRY = "🐪"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

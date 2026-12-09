#!/usr/bin/env python3
"""Write one line -- a cat's review of its human's life choices -- to /output/entry.txt.

Stdlib only, no network, deterministic: the same line every run.
"""

import os

LINE = "You traded naps, sunlight, and a perfectly good box for a glowing rectangle that has never once petted you back."

# The gate requires one line of 1-199 characters: refuse to write anything else.
assert "\n" not in LINE and 1 <= len(LINE) <= 199, "entry line must be a single line of 1-199 characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

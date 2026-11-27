#!/usr/bin/env python3
"""One Emoji, One Dream Vacation.

Writes exactly one emoji to $MAKEFUN_OUTPUT_DIR/entry.txt:
U+1F30C MILKY WAY — the aurora borealis over an Arctic night sky,
a postcard of the dream trip: standing in Iceland watching a green
sky move overhead, the one night you would cross the world for.

Standard library only. Deterministic: the same single emoji on
every run, no input read, no network, no randomness.
"""

import os
import sys

AURORA = "\U0001F30C"


def output_path() -> str:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, "entry.txt")


def main() -> int:
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(AURORA)
    # Self-check: the gate wants UTF-8 text of 1-8 characters, and this
    # entry is exactly one emoji — refuse to pass silently if that ever
    # stops being true.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != AURORA:
        print("entry.txt is not exactly one emoji", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

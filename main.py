#!/usr/bin/env python3
"""The washing machine settles its coin-and-tissue account with one sock."""

import os
import sys
from pathlib import Path

TITLE = "Fourteen Coins, Three Tissues, One Sock Even"
LINE = (
    "I kept the grey sock with the hole in its toe: you fed me 14 coins, "
    "3 tissues and a bra wire this month, so consider us even at one sock."
)


def main() -> int:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"line must be 1-160 chars, got {len(LINE)}")
    if "\n" in LINE or LINE.startswith(('"', "'")):
        raise ValueError("one line only, no quotes around the whole line")
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    print(f"wrote entry.txt ({len(LINE)} chars): {LINE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

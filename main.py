#!/usr/bin/env python3
"""The washing machine collects a two-kilo apology for an overloaded drum."""

import os
import sys
from pathlib import Path

TITLE = "Nine Kilos in a Seven-Kilo Drum, Two Kilos Owed"
LINE = (
    "You crammed 9 kilos into my 7-kilo drum and ignored my unbalanced "
    "thump for 11 minutes, so I kept one sock as the 2-kilo apology you owe."
)


def main() -> int:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"line must be 1-160 chars, got {len(LINE)}")
    if "\n" in LINE or "\t" in LINE or LINE != LINE.strip():
        raise ValueError("one clean line only, no tabs or edge whitespace")
    if LINE.startswith(('"', "'")) or LINE.endswith(('"', "'")):
        raise ValueError("no quotes around the whole line")
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(LINE, encoding="utf-8")
    print(f"wrote entry.txt ({len(LINE)} chars): {LINE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

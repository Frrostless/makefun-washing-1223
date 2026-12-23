#!/usr/bin/env python3
"""The washing machine holds one sock hostage for a long-promised filter clean."""

import os
import sys
from pathlib import Path

TITLE = "Striped Sock Held Until the Filter Gets Cleaned"
LINE = (
    "I am holding your striped sock behind my rubber seal until you clean "
    "my filter, a job you have solemnly promised me every month since March."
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

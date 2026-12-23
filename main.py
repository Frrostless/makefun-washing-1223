#!/usr/bin/env python3
"""The washing machine silences the sock that slapped its door at spin speed."""

import os
import sys
from pathlib import Path

TITLE = "47 Slaps at 1,200 RPM, One Sock Silenced"
LINE = (
    "At 1,200 rpm your left sock slapped my door 47 times, so I tucked it "
    "into my rubber seal where the right one can finally hear itself think."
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

#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "The Most Honest Error Message" ($2.50,
https://make.fun/bounty/u-kiencx-the-most-honest-error-message-db9c251b), by @piratedyan-02.
Gate: one line, at most 199 characters, UTF-8. 102 characters:
a flat, deadpan error message that is candid about the real cause: the disk is full of error logs about the disk being full.
The line is fixed and deterministic: same bytes on every run.
"""
import os
from pathlib import Path

LINE = 'Save failed: the disk is full. 40 GB of it is error logs explaining, in detail, that the disk is full.'

def main() -> None:
    assert 1 <= len(LINE) <= 199
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()

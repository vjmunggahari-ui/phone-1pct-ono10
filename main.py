#!/usr/bin/env python3
"""Phone at 1%: The Funniest Excuse.

The phone's excuse for dying at 1%: its last job was lighting up to
say storage is full. Writes the one line to entry.txt in
$MAKEFUN_OUTPUT_DIR if set, else /output.
"""

import os
import sys

LINE = (
    "I'm at 1% because my last job was lighting up to say your storage "
    "is full — I died delivering my own obituary."
)


def main():
    assert 1 <= len(LINE) <= 140 and LINE.strip() and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

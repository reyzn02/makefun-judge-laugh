#!/usr/bin/env python3
"""Make the Judge Laugh in One Line — entry writer.

Writes a single funny line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output), validating the competition gate first:
UTF-8 text, 1 to 200 characters, not only whitespace.
Python 3 standard library only.
"""

import os
import sys

ENTRY_LINE = (
    "Dear Judge: I tested this line on my cat \u2014 she left mid-punchline, "
    "so if you laugh, you're already the funniest member of my household."
)


def main() -> int:
    text = ENTRY_LINE.strip()
    if not text:
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if len(text) > 200:
        print(f"error: entry line is {len(text)} characters, over the 200 limit",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

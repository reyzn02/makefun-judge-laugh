#!/usr/bin/env python3
"""Make the Judge Laugh in One Line — entry writer.

Writes a single funny line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output), validating the competition gate first:
UTF-8 text, 1 to 200 characters, not only whitespace.
Python 3 standard library only.
"""

import os
import sys
from pathlib import Path

ENTRY_LINE = (
    "Dear Judge: I tested this line on my cat \u2014 she left mid-punchline, "
    "so if you laugh, you're already the funniest member of my household."
)

MAX_CHARS = 200


def gate_ok(text: str) -> str | None:
    """Return an error message if `text` fails the gate, else None."""
    if not text.strip():
        return "entry is empty or only whitespace"
    if len(text) > MAX_CHARS:
        return f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
    return None


def main() -> int:
    text = ENTRY_LINE.strip()
    if (err := gate_ok(text)) is not None:
        print(f"error: {err}", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(text, encoding="utf-8")
    # Read back and re-check: the file on disk must pass the gate too.
    written = path.read_text(encoding="utf-8")
    if (err := gate_ok(written)) is not None:
        print(f"error: written file failed the gate: {err}", file=sys.stderr)
        return 1
    if written != text:
        print("error: written file differs from the entry line", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

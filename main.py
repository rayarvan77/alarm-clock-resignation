#!/usr/bin/env python3
"""Alarm clock resignation letter, in one line.

Writes the clock's resignation to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt) and enforces the brief's gate:
one line, 1-199 characters, not only whitespace.
Python 3.13 standard library only, deterministic, no network.
"""

import os
import sys

# The resignation, in the clock's own dead-serious voice:
# a grievance (nine years of 6 a.m. starts, 4,000 snoozes),
# a last day (Monday) and a handover (the radio has agreed to cover).
LINE = (
    "I hereby resign, effective Monday: nine years of 6 a.m. starts "
    "and 4,000 snoozes breach our contract, so I am returning my "
    "batteries and leaving mornings to the radio, which has agreed "
    "to cover."
)

MAX_CHARS = 199


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    line = LINE
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert line.strip(), "entry must not be only whitespace"
    assert 1 <= len(line) <= MAX_CHARS, (
        f"entry is {len(line)} chars, limit is 1-{MAX_CHARS}"
    )

    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")

    # Verify what was actually written, not just what we intended.
    with open(path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    assert written == line + "\n", "written entry differs from the line"
    assert len(written.rstrip("\n")) == len(line), "written length mismatch"

    print(f"wrote {path} ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

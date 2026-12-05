#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes one line, at most 140 characters, naming the pettiest thing a piece
of software has ever done to a person. The line is printed to stdout and
written to $MAKEFUN_OUTPUT_DIR/entry.txt, the file the judge reads.
"""
import os
import sys

LINE = "My password manager forgot my password, then locked me out for asking it twice."


def main() -> int:
    line = LINE.strip()
    if not line or len(line) > 140 or "\n" in line or "\r" in line:
        print("entry line invalid: must be one line of 1-140 characters",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

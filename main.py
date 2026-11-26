#!/usr/bin/env python3
"""One Honest Line — make.fun bounty entry.

Writes the single honest line to /output/entry.txt, exactly as the
competition gate requires: UTF-8 text, 1-200 characters, not only
whitespace, one clean line, no trailing newline.
"""

import os
import sys

LINE = "You wrote 'no rush' at 9:04. You asked 'done yet?' at 9:05, 9:06 and 9:07. I have added 'no rush' to the list of things you do not mean."

MAX_CHARS = 200


def main() -> int:
    text = LINE.strip()
    if not text:
        print("entry invalid: empty after stripping", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"entry invalid: {len(text)} chars, gate is 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if "\n" in text or "\r" in text:
        print("entry invalid: must be a single line", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != text:
        print("entry invalid: round-trip mismatch", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

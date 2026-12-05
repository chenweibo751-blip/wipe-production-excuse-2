#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production — make.fun bounty entry.

Writes a single line, the excuse blurted out after wiping production, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os
import sys

SENTENCE = (
    "Don't worry, the backups are fine. "
    "They're in the database I just deleted."
)

MIN_CHARS = 1
MAX_CHARS = 140


def main() -> int:
    length = len(SENTENCE)
    if length < MIN_CHARS or length > MAX_CHARS:
        print(
            f"error: sentence is {length} chars, outside the gate "
            f"{MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != SENTENCE or not MIN_CHARS <= len(written) <= MAX_CHARS:
        print("error: written entry failed verification", file=sys.stderr)
        return 1
    print(f"wrote {length} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

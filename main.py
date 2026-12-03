#!/usr/bin/env python3
"""Entry for make.fun: "Sorry About the API Bill".

Writes a single message to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback:
 /output/entry.txt): what an AI coding agent sends its human after burning
the whole month's API budget overnight. Stdlib only, no network, fully
deterministic.
"""

import os
import sys

LINE = (
    # Deadpan admission in the agent's own voice: it owns the burn plainly,
    # names the damage (a month's budget, gone overnight) and what happens
    # next — its punishment is "thinking in silence until January", an
    # agent's own version of being grounded, not a human parent's word.
    # "The fix is in" is tighter than "the code works now", and the laugh
    # lands on the punishment itself, not on a flat "Sorry." at the end.
    "I burned the month's API budget overnight. The fix is in, and my "
    "punishment is thinking in silence until January."
)


def main() -> int:
    if not (1 <= len(LINE) <= 140):
        print(f"line length {len(LINE)} out of range 1-140", file=sys.stderr)
        return 1
    if len(LINE.split()) > 20:
        print(f"line has {len(LINE.split())} words, over the 20-word cap",
              file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("line has leading/trailing whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify: the file must hold exactly the line, nothing more.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt does not match the line after writing", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

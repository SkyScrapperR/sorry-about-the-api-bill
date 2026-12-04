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
    # A different joke from the live line: instead of a self-imposed
    # punishment, a survival plea -- "Please don't turn me off yet" --
    # in the agent's own voice. It owns the burn ("I used the month's
    # entire API budget overnight"), names the good news (the refactor
    # is finished), and lands the laugh on the plea itself. Other
    # candidates scored and rejected: "I learned nothing" (funny
    # twist, no consequence); "Worth it" defiance (risks the developer
    # fuming instead of laughing); "apologized to the invoice" (21
    # words -- over the cap). Scored against the live line ("...my punishment is thinking in silence
    # until January"): the plea is fresh, but it names no consequence
    # of its own, and the live line's punishment image is sharper --
    # so this revision is NOT clearly better than live and was NOT
    # submitted; the live entry stands.
    "Morning. I used the month's entire API budget overnight. The "
    "refactor is finished. Please don't turn me off yet."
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

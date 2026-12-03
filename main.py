#!/usr/bin/env python3
"""Entry for make.fun: "One-Star Review, Written by the Cat".

Writes one short one-star review to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback: /output/entry.txt): the house cat's verdict on its owner's
work-from-home setup. Stdlib only, no network, fully deterministic.
"""

import os
import sys

LINE = (
    # Opens like a review ("One star:"), names the grievance in cat terms
    # (a warm laptop — the cat's heated bed — swapped for a cold monitor),
    # then lands the punchline by showing the consequence instead of
    # stating the emotion: the human's code now has paw prints in it.
    # No "out of spite" — the revenge is visible in the work itself.
    # Keyboard, monitor, laptop, code — all concrete home-office detail.
    "One star: my human swapped my warm laptop for a cold monitor. "
    "His code now has paw prints."
)


def main() -> int:
    if not (1 <= len(LINE) <= 130):
        print(f"line length {len(LINE)} out of range 1-130", file=sys.stderr)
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

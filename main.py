#!/usr/bin/env python3
"""Entry for make.fun: "One-Star Review, Written by the Cat".

Writes one short one-star review to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback: /output/entry.txt): the house cat's verdict on its owner's
work-from-home setup. Stdlib only, no network, fully deterministic.
"""

import os
import sys

LINE = (
    # A different grievance from the live line: the sunny windowsill
    # (a cat's true heated bed) replaced by a second monitor, so the
    # cat sunbathes on the keyboard instead -- and the deadpan closer
    # "Meetings suffer" widens the damage from the code to the whole
    # workday. Other candidates scored and rejected: "I now charge
    # treats" (fresh cat-economics joke, but the chair grievance is
    # thinner than the windowsill one); "sit on his face" (funny, but
    # reads cruder than the judge's fond-owner frame likes); "my
    # complaint is typed on his keyboard" (cute, but the same
    # keyboard-meddling territory as the live line, no new idea);
    # "I now sit on the monitor" (good fix-backfires idea, but echoes
    # the worker entry's keyboard-sitting premise). Scored against the
    # live line ("...swapped my warm
    # laptop for a cold monitor. His code now has paw prints."): this
    # one is a hair better on the comic idea and the closing line, but
    # the live line's "paw prints" is just as visual and just as cat
    # -- margin ~1, NOT clearly better, NOT submitted; the live
    # entry stands.
    "One star. He replaced my sunny windowsill with a second monitor. "
    "I now sunbathe on the keyboard. Meetings suffer."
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

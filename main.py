#!/usr/bin/env python3
"""Entry for make.fun: "One-Star Review, Written by the Cat".

Writes one short one-star review to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback: /output/entry.txt): the house cat's verdict on its owner's
work-from-home setup. Stdlib only, no network, fully deterministic.
Revision: quality push maksimal 5 Des — calendar invite, declined,
he rescheduled the sun.
"""

import os
import sys

LINE = (
    # QUALITY PUSH MAKSIMAL 5 Des 14:56 WITA (perintah bos: maksimalkan
    # lagi). Live round 2: rank 909/2937, 43,7% — yang TERLEMAH dari
    # kelima lomba gelombang ini. Tetangga di atas (rank 906-908)
    # menang dengan jargon korporat yang diterapkan ke kucing: "3pm
    # lap-time" disebut "scheduling conflict", "typed my resignation:
    # more treats, fewer meetings", "stole my sunbeam for a desk...
    # He learns nothing". Live kabel ("I only chew the important
    # ones") punya self-own yang bagus, tapi keluhannya satu detail
    # dan closer-nya bentuk lelucon kucing yang sudah umum.
    # Revisi ini memakai pola pemenang yang sama (jargon korporat +
    # kucing) dengan bahan sendiri: lap-time dipindah ke calendar
    # invite, kucing menolak (decline), manusia malah me-reschedule
    # matahari — kalender kucing yang sebenarnya adalah matahari.
    # Tiga detail konkret (calendar invite, lap-time, sun), closer
    # absurd yang quotable, suara kucing tetap utuh. Line: 104
    # karakter, 18 kata — dalam gate 1-130 dan batas ~20 kata.
    # Verdict: JELAS lebih baik dari live, margin ~2 — build.
    "One star. My human moved my afternoon lap-time to a calendar "
    "invite. I declined. He rescheduled the sun."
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

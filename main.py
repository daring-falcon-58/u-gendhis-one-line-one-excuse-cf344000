#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry (u-gendhis-one-line-one-excuse-cf344000).

Prints the chosen excuse line exactly once: one line, 67 characters,
no extra output. The line was picked from 36 scored candidates
(see candidates.md): patch-note voice, twist in the final word.

Second pass (from the pass-1 verification finding): the docstring had
claimed 64 chars while the line is actually 67, so the program now
enforces the comp's constraints itself — a single line of at most 200
characters — and fails loudly instead of printing a bad line.

Third pass (from the live status check on the submitted entry): the
dev-phase grade run found no file at /output/entry.txt, so the judge
had nothing to compare — the program only printed the line to stdout.
It now also writes the exact same line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output), so the grade run can read it.
"""

import os

LINE = "Patch notes for the delay: fixed a bug where the game was finished."

MAX_CHARS = 200


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, over {MAX_CHARS}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

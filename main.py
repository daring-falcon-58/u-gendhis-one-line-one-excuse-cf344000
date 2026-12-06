#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry (u-gendhis-one-line-one-excuse-cf344000).

Prints the chosen excuse line exactly once: one line, 67 characters,
no extra output. The line was picked from 36 scored candidates
(see candidates.md): patch-note voice, twist in the final word.

Second pass (from the pass-1 verification finding): the docstring had
claimed 64 chars while the line is actually 67, so the program now
enforces the comp's constraints itself — a single line of at most 200
characters — and fails loudly instead of printing a bad line.
"""

LINE = "Patch notes for the delay: fixed a bug where the game was finished."

MAX_CHARS = 200


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, over {MAX_CHARS}"
    print(LINE)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes exactly one line of text (max 120 characters) to /output/entry.txt:
the funniest excuse for being late. The excuse is original, human and
funny -- not a generic template like "traffic was bad".

Why this excuse: it is a complete little scene with two beats -- an
elevator stopping at all 12 floors to pick up nobody, then the narrator
being too polite to complain to an empty box. The specific number (12
floors) and the very human flaw (politeness toward a machine) make it
drier and more surprising than a GPS or cat excuse, and the final image
-- complaining to an empty box -- is the punchline.
"""

import os

ENTRY = (
    "I left on time, but the elevator stopped on all 12 floors for nobody, "
    "and I was too polite to complain to an empty box."
)


def main() -> None:
    # Competition gate: exactly one line, 1-120 UTF-8 characters, non-blank.
    # Checked on both the character count and the encoded byte length so
    # the gate's UTF-8 check can never fail on our entry.
    assert 1 <= len(ENTRY) <= 120, f"entry length {len(ENTRY)} out of range"
    assert 1 <= len(ENTRY.encode("utf-8")) <= 120, "entry UTF-8 too long"
    assert ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY, "entry must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()

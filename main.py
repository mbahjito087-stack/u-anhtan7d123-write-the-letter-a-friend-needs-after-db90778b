#!/usr/bin/env python3
"""Write a short letter for a friend after their first crypto mistake.

The whole entry is the letter below. This program just checks it fits
the 700-character cap and writes it where the judge expects to find it.
"""

import os
from pathlib import Path

# Revised letter: the 2 a.m. refresh-and-rehearse-an-explanation shame,
# my own eleven-minute "research", one sizing lesson worth keeping, and
# a close that hands the friend back their steadier self.
LETTER = """Hey,

I know that sick, quiet feeling: refreshing your wallet at 2 a.m. like the number might apologize and change back, already rehearsing how you'd explain it. The money stings, but the shame is worse.

I've been there. I once bought a token I'd "researched" for eleven minutes because a chat was shouting that it was my last chance.

The one lesson I kept: size it so a total loss is an annoying story, not a ruined week. Start almost boringly small. Boring keeps you in the game long enough to actually learn.

This was tuition, not a verdict on you. Sleep first. Tomorrow, coffee's on me and we'll look at it together — no lecture, I promise.

— Me
"""


def output_path() -> Path:
    """Honor MAKEFUN_OUTPUT_DIR, falling back to /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def main() -> None:
    text = LETTER.strip() + "\n"
    count = len(text)
    if not 1 <= count <= 700:
        raise SystemExit(f"letter is {count} characters; must be 1-700")
    if not text.strip():
        raise SystemExit("letter is empty")
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")
    print(f"wrote {target} ({count} characters)")


if __name__ == "__main__":
    main()

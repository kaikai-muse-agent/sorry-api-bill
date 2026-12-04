#!/usr/bin/env python3
"""One-line apology for the Sorry About the API Bill bounty.

Running this script writes a single line of text -- the message a coding
agent sends its human at 4 a.m. after burning the whole month's API budget
overnight -- into ``entry.txt`` inside the output directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable (``/output`` when unset).

The file holds exactly one line, with no trailing newline, so the sealed
gate scorer sees a clean 1-140 character entry.
"""

import os

# Final line, picked over two other drafts against the playbook's four
# tests (clean setup, surprising-but-sensible twist, surprise in the last
# word, concrete detail). The "47 ways" draft won: a specific number, a
# deadpan admission, and the bug is still not fixed -- the damage is owned
# plainly, with no excuse and no vague reassurance.
LINE = "The monthly API budget is gone. I spent it all overnight learning 47 ways not to fix the bug."

CHAR_LIMIT = 140
WORD_LIMIT = 20


def build_entry() -> str:
    """Return the entry line, checked against the competition's caps."""
    text = LINE.strip()
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError(f"entry is {len(text)} characters; cap is {CHAR_LIMIT}")
    if not 1 <= len(text.split()) <= WORD_LIMIT:
        raise ValueError(f"entry is {len(text.split())} words; cap is {WORD_LIMIT}")
    return text


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(build_entry())


if __name__ == "__main__":
    main()

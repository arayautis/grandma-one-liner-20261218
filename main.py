#!/usr/bin/env python3
"""Grandma's Funniest One-Liner.

Writes one line (at most 120 characters) to /output/entry.txt: the
funniest text a grandma would send. One concrete detail (Grandad's
ashes in the biscuit tin), one absurd household rule (DO NOT DUNK),
and the warm punchline saved for the final words before the sign-off.
"""

import os

# The joke is the household logic: the tin is labelled like a biscuit
# rule, then the reason turns morbid into affectionate — he wanted to
# stay close to the tea. The sign-off "Love, Gran" is what makes it
# read as her text rather than a caption, so it stays even though the
# laugh itself lands on "tea", one beat before it.
LINE = (
    "Grandad's ashes live in the biscuit tin marked DO NOT DUNK. "
    "He always wanted to stay close to the tea. Love, Gran"
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()

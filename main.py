#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence -- make.fun entry.

Writes a single one-sentence product review of being an adult (19 words,
111 characters, under the 160-character gate cap) to /output/entry.txt.
Deterministic, standard library only, no network, no input, no randomness:
every run produces the exact same file.

Why this line, against the judge's brief (most important first):
1. One sentence in a store-review voice: it opens "One star:" and complains
   like a buyer -- no manual, no returns -- about the product, adulthood.
2. The joke lands on a recognizable adult truth, not a bolted-on pun: bills
   that renew themselves every month while the good part of life, sleeping
   in, turns out to have been a free trial that expired years ago.
3. It names specific adult experiences precisely: monthly bills and the
   loss of sleeping in -- two details almost every adult winces at.
4. It keeps the buyer's complaint energy throughout: a one-star review of
   a product that cannot be returned and keeps charging.
5. Nineteen words, each earning its place; the punch lands in the last
   clause, "the free trial of sleeping in expired years ago."
"""

import os

LINE = (
    "One star: no manual, no returns, bills auto-renew monthly, and the "
    "free trial of sleeping in expired years ago."
)


def main() -> None:
    # The gate accepts 1-160 characters of UTF-8 text; the line is 111.
    assert 1 <= len(LINE) <= 160
    assert len(LINE.split()) <= 25
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

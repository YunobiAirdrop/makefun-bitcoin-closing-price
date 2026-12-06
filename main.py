#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December - make.fun entry.

Writes one short text to /output/entry.txt holding exactly two things:
one exact BTC/USDT price call for the Binance daily close on
7 December 2026, and one sentence of concrete reasoning.

Market basis (Binance BTC/USDT daily candles, UTC, fetched 2026-12-06):
  Nov 25 - Dec 2 closes: 58,935 to 60,577 (tight range near $60k)
  Dec 3 close 52,853 (low 50,855) on 126,859 BTC volume - crash begins
  Dec 4 close 45,500 (low 42,000) on 126,344 BTC volume
  Dec 5 close 43,079 (low 40,833) on 130,652 BTC volume - capitulation
  Dec 6 early: 44,267, first bounce day, holding above 42,939
Call: the relief bounce runs into trapped supply at the Dec 4 close
(45,500) and stalls just beneath it, closing at $45,386.
"""

import os

PRICE = "45,386"

REASON = (
    "the post-capitulation bounce off the $40,833 low runs into trapped "
    "supply at the $45,500 December 4 close and stalls just beneath it."
)

TEXT = f"BTC/USDT closes December 7 at ${PRICE} because {REASON}"


def check_text(text):
    """Self-check the composed entry before it is written.

    The bounty allows one short text: at most 240 characters carrying
    exactly one "$" price call (the predicted close, ${PRICE}); the other
    dollar figures inside REASON are market levels, not calls.
    """
    assert len(text) <= 240, "entry text is over 240 characters"
    assert text.count("$" + PRICE) == 1, "entry must state exactly one price call"
    return text


def write_entry(path):
    text = check_text(TEXT)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    write_entry("/output/entry.txt")

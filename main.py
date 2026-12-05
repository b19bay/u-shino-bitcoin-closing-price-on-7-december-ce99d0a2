#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun entry.

A single stdlib-only program that writes one exact Bitcoin price in USD
for the Binance BTC/USDT daily close on 7 December, plus one sentence of
concrete reasoning naming the level, the flow and the catalyst behind
that number. One price, one sentence, no hedge, no range.

Re-grounded at build time (6 Dec ~05:00 WIB, CoinGecko / CoinGlass /
Finnhub): spot ~$43,300, 6 Dec recovery high $44,997, flush low $40,832,
next catalyst the Dec 9 Fed decision. The levels are unchanged from the
riset anchor, so the call stands at $44,400 — just under the recovery
high, inside the stall zone.

Output: MAKEFUN_OUTPUT_DIR/entry.txt (UTF-8, 1-240 characters).
Deterministic: the same text every run.

Measured from the written file: 138 characters, exactly one price plus
one sentence, exactly 3 dollar signs (the call + the two levels), zero
hedge words (no roughly / around / about).
"""

import os

ENTRY = (
    "$44,400. The bounce stalls under the $44,997 Friday recovery high "
    "after the $40,832 flush, with no catalyst before the Dec 9 Fed decision."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""ETH Tomorrow forecast entry for make.fun.

Writes one short ETH forecast for Dec 6, 2026 to /output/entry.txt:
a price call, the thesis behind it, and a checkable invalidation level.
Stdlib only; no network; deterministic.
"""

import os

FORECAST = (
    "CALL: ETH $1,400 by the Dec 6 close (from ~$1,293). "
    "THESIS: today's -17% flush to $1,243 was a liquidation cascade "
    "($3.8B wiped on Dec 4), not orderly selling, so the forced sellers "
    "are spent; $1,243 was tapped twice and held, and late shorts piled "
    "in at the lows with funding negative. The path of least resistance is a relief rally to "
    "the $1,400 shelf (Dec 4 close, the breakdown level) as shorts cover "
    "into thin weekend bids. "
    "INVALIDATION: a daily close below $1,243 breaks the double bottom - "
    "thesis dead, next stop $1,150."
)


def main():
    text = FORECAST.strip()
    assert 1 <= len(text) <= 600, f"entry length {len(text)} outside 1-600"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

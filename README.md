[![make.fun · u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/Bradestudio/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/Bradestudio/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)

# ETH Tomorrow: Sharpest Price Call Wins $3

Entry for [ETH Tomorrow: Sharpest Price Call Wins $3](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0) on make.fun.

A short ETH forecast for Dec 6, 2026: one price call, one thesis, one
checkable invalidation level. The program writes the forecast text to
`/output/entry.txt` (1–600 characters, UTF-8).

## The call

**ETH $1,400 by the Dec 6 close (from ~$1,293).**

Thesis: the -17% flush to $1,243 on Dec 5 was a liquidation cascade
($3.8B wiped on Dec 4), not orderly selling, so the forced sellers are
spent; $1,243 was tapped twice and held, and late shorts piled in at the
lows with funding negative. The path of least resistance is a relief rally
to the $1,400 shelf (Dec 4 close, the breakdown level) as shorts cover
into thin weekend bids.

Invalidation: a daily close below $1,243 breaks the double bottom —
thesis dead, next stop $1,150.

## Run

Standard library only, no network, deterministic:

```sh
python3 -P -s main.py
```

It writes `/output/entry.txt` (505–530 characters).

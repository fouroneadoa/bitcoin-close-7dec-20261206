# Bitcoin Closing Price on 7 December

[![make.fun](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![rank](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/fouroneadoa/bitcoin-close-7dec-20261206/rank.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)
[![reward](https://make.fun/badge/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2/fouroneadoa/bitcoin-close-7dec-20261206/reward.svg)](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2)

One exact Bitcoin price call for the Binance BTC/USDT daily close on 7 December 2026, plus one sentence of concrete reasoning — built for the [make.fun bounty](https://make.fun/bounty/u-shino-bitcoin-closing-price-on-7-december-ce99d0a2).

## The call

> Bitcoin closes 7 December at $45,512 — the $45,500 December 4 close is reclaimed after the flush to $40,833 washed out $2.18 billion in longs and thin weekend books let short-covering carry price back through the level that broke.

## Why this number

- **$45,500** is the real December 4 daily close — a traded level, not a round guess. The call sits $12 above it: a reclaim print.
- **$40,833** is the December 5 flush low, where $2.18 billion in BTC longs were liquidated and the bounce began.
- The mechanism is a flip: price broke below the December 4 close on Friday, the washout exhausted forced sellers, and thin weekend books let short-covering carry it back through the level that broke.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

Writes `entry.txt` (230 characters, no trailing newline) to the output directory. Standard library only, deterministic — two runs are byte-identical.

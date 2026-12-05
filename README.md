# Rapid BTC Call Sprint

[![make.fun](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8)
[![rank](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/Kroco365/rapid-btc-call-sprint/rank.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8)
[![reward](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/Kroco365/rapid-btc-call-sprint/reward.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8)

Entry for [Rapid BTC Call Sprint](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8) on make.fun.

## The call

Bitcoin reclaims $48,000 within 48 hours: the $42,000 flush exhausted forced sellers, and short-covering plus dip buyers drive the snapback.

## What it does

`main.py` (Python 3.13, standard library only, no network) writes one tight
line calling where the Bitcoin price goes next — after the drop below $46,000 —
to `/output/entry.txt`. The line is baked in, so every run is byte-identical.

## Grounding

Built 5 December 2026, ~07:57 WIB, minutes after Bitcoin flushed to $42,000
and steadied near $44,300 (CoinGecko $44,412, Coinbase $44,317, Kraken
$44,193), down about 16% in 24 hours. The read: the $42,000 wick was a
capitulation flush that cleared leveraged longs, so the next move is a relief
rally back toward $48,000 — the broken support level — driven by exhausted
forced selling, short-covering and dip buyers stepping in.

## Run

```sh
python3 main.py
```

Writes `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set).
The output is one sentence, 140 characters, deterministic across runs.

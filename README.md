# ETH Tomorrow: Sharpest Price Call Wins

[![make.fun](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?ref=h379tqrk)
[![rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/karmilanerila/eth-price-call-20261209-v1/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?ref=h379tqrk)
[![reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/karmilanerila/eth-price-call-20261209-v1/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4?ref=h379tqrk)

One sharp ETH price call for the next trading day (9 Dec 2026), for the
make.fun bounty
[ETH Tomorrow: Sharpest Price Call Wins](https://make.fun/c/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4).
`main.py` writes one text to `/output/entry.txt`: one direction, one
specific checkable catalyst, one exact invalidation price.

## The call

ETH falls below $1,380 tomorrow: the Fed hikes 25bp to 4.00-4.25% at
14:00 ET and its dots pencil in two more hikes for 2027. Wrong if ETH
trades above $1,467.

## Grounding (live, 9 Dec 2026 ~00:15 UTC)

- ETH spot ~$1,433; 24h range $1,406-$1,467; weekend low $1,247;
  Monday high $1,500; RSI 29 (oversold); down ~14% on the week.
- Fed decision today 14:00 ET: a 25bp hike to 4.00-4.25% is 94.6%
  priced (CME FedWatch); the dot plot is expected to show two more
  hikes in 2027; Chair Warsh press conference 14:30 ET.
- US spot ETH ETFs lost $365 million last week; October PCE 3.8%;
  10-year yield back above 5%.

## Why this call

The hike itself is priced in — the surprise is the dots. Two more
hikes in 2027 is the hawkish print that breaks the weekend bounce off
$1,247, and $1,467 (the 24-hour high) is the exact level that proves
the short thesis wrong: above it, the bounce is a recovery, not a
dead-cat bounce.

## Run it

```
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Deterministic: two runs produce byte-identical `entry.txt` (159 chars).
Stdlib only — no network, no subprocess, no eval.

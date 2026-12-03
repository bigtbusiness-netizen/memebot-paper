"""Exit-rule backtest on the tracker's saved price paths.

Each coin path is [minute, high, low, close] as multiples of the first-sight price. For every exit rule we
simulate a $2 paper buy and report the average result AFTER the bot's real cost model (4% per side +
$0.07/tx + $0.14 rent on a $2 stake). Rules are chosen on the OLDER half of coins and checked on the NEWER
half, so a rule that only fits noise shows up as a collapse on the second half.

Conservative fills: inside one candle the stop is assumed to hit before the take-profit; stops fill at the
stop level (real fills on a dump are often worse).
Usage: python tracker/exits.py coins.jsonl|paths.json
"""
from __future__ import annotations

import itertools
import json
import sys

STAKE, HAIRCUT, FEE_TX, RENT = 2.0, 0.04, 0.07, 0.14


def sim(path, tp, frac, trail, stop, tmax, delay):
    """Returns net result per trade as a fraction of the stake (e.g. -0.17)."""
    pre = [p for p in path if p[0] <= delay]
    pts = [p for p in path if p[0] > delay]
    entry = pre[-1][3] if (delay > 0 and pre) else 1.0  # no trades yet -> price still at first sight
    if not pts or entry <= 0:
        return None
    left, got, tx, peak, hit = 1.0, 0.0, 1, 0.0, False
    sl = 1 - stop
    last = 1.0
    for m, h, lo, c in pts:
        if m - delay > tmax:
            break
        h, lo, c = h / entry, lo / entry, c / entry
        last = c
        if lo <= sl:                                   # stop first (conservative)
            got += left * sl; left = 0; tx += 1; break
        if hit and trail and lo <= peak * (1 - trail):
            got += left * peak * (1 - trail); left = 0; tx += 1; break
        if not hit and tp and h >= 1 + tp:
            got += frac * (1 + tp); left -= frac; tx += 1; hit = True; peak = 1 + tp
            if left <= 1e-9:
                break
        if hit:
            peak = max(peak, h)
    if left > 1e-9:
        got += left * last; tx += 1
    gross = got * (1 - HAIRCUT) / (1 + HAIRCUT)
    return gross - 1 - (FEE_TX * tx + RENT) / STAKE


GRID = dict(
    tp=[0.15, 0.25, 0.4, 0.6, 1.0, 1.5, 3.0],
    mode=[(1.0, 0.0), (0.5, 0.2), (0.5, 0.3)],   # (fraction sold at TP, trailing stop on the rest)
    stop=[0.1, 0.15, 0.2, 0.25, 0.35, 0.5],
    tmax=[3, 5, 10, 20, 45, 90],
    delay=[0, 2],                                  # minutes between first sight and the buy
)


def run(coins):
    coins = sorted([c for c in coins if c.get("path")], key=lambda c: c["t"])
    half = len(coins) // 2
    a, b = coins[:half], coins[half:]

    def score(rows, r):
        xs = [x for x in (sim(c["path"], *r) for c in rows) if x is not None]
        return (sum(xs) / len(xs), sum(x > 0 for x in xs) / len(xs), len(xs)) if xs else (0, 0, 0)

    res = []
    for tp, (frac, trail), stop, tmax, delay in itertools.product(*GRID.values()):
        r = (tp, frac, trail, stop, tmax, delay)
        res.append((score(a, r)[0], r))
    res.sort(reverse=True)
    def fmt(r):
        tp, frac, trail, stop, tmax, delay = r
        sell = "sell all" if frac == 1 else f"sell half, trail {trail:.0%}"
        return f"TP +{tp:.0%} {sell} | stop -{stop:.0%} | time {tmax}m | buy {delay}m after sight"
    print(f"coins with paths: {len(coins)} (older half {len(a)}, newer half {len(b)})")
    bot = (1.0, 0.5, 0.3, 0.35, 45, 2)
    for name, r in [("CURRENT BOT RULE", bot)] + [(f"best #{i + 1} on older half", x[1]) for i, x in enumerate(res[:10])]:
        sa, sb, al = score(a, r), score(b, r), score(coins, r)
        print(f"{name:24} {fmt(r):62} | older {sa[0]:+6.1%} | NEWER {sb[0]:+6.1%} (win {sb[1]:.0%}) | all {al[0]:+6.1%}")
    pos = [x for x in res if x[0] > 0]
    print(f"rules positive on older half: {len(pos)} of {len(res)}")
    return res


if __name__ == "__main__":
    src = sys.argv[1]
    if src.endswith(".json"):
        d = json.load(open(src))
        coins = [dict(v, mint=k) for k, v in d.items()]
    else:
        coins = [json.loads(ln) for ln in open(src) if ln.strip()]
    run(coins)

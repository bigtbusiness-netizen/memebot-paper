"""Our own entry signal: a 0-100 score built only from live order flow. No external AI.

Components (max points):
  buy_pressure   25  share of 5m txns that are buys            (50% -> 0, 75%+ -> 25)
  vol_accel      25  5m volume vs the 1h average 5m volume     (1x -> 0, 3x+ -> 25)
  momentum       20  5m price change in the healthy zone       (+2..+25% best)
  depth          15  liquidity / FDV                           (5% -> 0, 20%+ -> 15)
  activity       15  number of 5m txns (crowd size)            (50 -> 0, 300+ -> 15)
  smart_money    10  GMGN smart-money (+4 each) and KOL (+3 each) wallets holding
Penalties:
  chasing       -15  5m change > +40% (buying the top of a candle)
  late          -15  1h change > +500% (move already happened)
  dumping       -20  price fell since the previous scan while sells outnumber buys

A token must score >= SIGNAL_MIN_SCORE on SIGNAL_CONFIRM_SCANS consecutive scans
before we buy, so a single spoofed candle can't trigger an entry.
"""
from __future__ import annotations

import time
from collections import deque

from .config import CFG
from .scanner import Market


def _lin(x: float, lo: float, hi: float, pts: float) -> float:
    if x <= lo:
        return 0.0
    if x >= hi:
        return pts
    return pts * (x - lo) / (hi - lo)


class Signals:
    def __init__(self):
        # mint -> deque of (ts, price, score)
        self.hist: dict[str, deque] = {}

    def score(self, m: Market) -> dict:
        parts: dict[str, float] = {}
        tx = m.buys_m5 + m.sells_m5
        parts["buy_pressure"] = _lin(m.buys_m5 / tx if tx else 0, 0.50, 0.75, 25)

        avg5 = m.vol_h1 / 12 if m.vol_h1 else 0
        accel = m.vol_m5 / avg5 if avg5 > 0 else 1.0
        parts["vol_accel"] = _lin(accel, 1.0, 3.0, 25)

        c = m.chg_m5
        if c <= 0:
            parts["momentum"] = 0.0
        elif c <= 2:
            parts["momentum"] = 10 * c / 2
        elif c <= 25:
            parts["momentum"] = 20.0
        else:
            parts["momentum"] = max(0.0, 20 - (c - 25))  # fades as the candle overextends

        if m.liquidity_usd and m.fdv:
            parts["depth"] = _lin(m.liquidity_usd / m.fdv, 0.05, 0.20, 15)
        else:
            parts["depth"] = 5.0  # bonding curve: unknown depth, neutral-low

        parts["activity"] = _lin(tx, 50, 300, 15)

        # GMGN extra: smart-money and KOL wallets holding (up to +10)
        smart = m.g("smart_degen_count") if hasattr(m, "g") else 0
        kol = m.g("renowned_count") if hasattr(m, "g") else 0
        parts["smart_money"] = min(10.0, 4 * smart + 3 * kol)

        pen: dict[str, float] = {}
        if m.chg_m5 > 40:
            pen["chasing"] = -15
        if m.chg_h1 > 500:
            pen["late"] = -15
        h = self.hist.get(m.mint)
        if h and m.price_usd < h[-1][1] and m.sells_m5 > m.buys_m5:
            pen["dumping"] = -20

        total = max(0, min(100, round(sum(parts.values()) + sum(pen.values()))))

        h = self.hist.setdefault(m.mint, deque(maxlen=10))
        h.append((time.time(), m.price_usd, total))

        need = CFG.signal_confirm_scans
        recent = [s for _, _, s in list(h)[-need:]]
        confirmed = len(recent) >= need and all(s >= CFG.signal_min_score for s in recent)

        return {
            "score": total,
            "confirmed": confirmed,
            "streak": f"{sum(s >= CFG.signal_min_score for s in recent)}/{need}",
            "parts": {k: round(v, 1) for k, v in {**parts, **pen}.items()},
            "accel": round(accel, 2),
        }

    def summary(self, r: dict) -> str:
        p = r["parts"]
        top = sorted(p.items(), key=lambda kv: -abs(kv[1]))[:3]
        return f"score {r['score']} ({', '.join(f'{k} {v:+g}' for k, v in top)}; vol x{r['accel']})"

    def prune(self, keep: set[str]):
        for k in list(self.hist):
            if k not in keep:
                del self.hist[k]

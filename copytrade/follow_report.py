"""SUMMARY.md for the copy-trade study. Usage: python copytrade/follow_report.py [signals.jsonl] [SUMMARY.md]"""
from __future__ import annotations

import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tracker"))
import exits  # noqa: E402

STAKE = 50.0          # the size a $50/day target needs
RULES = [             # (name, tp, frac, trail, stop, time, delay)
    ("old bot rule: +100% half, trail 30%, stop -35%, 45m", 1.0, 0.5, 0.3, 0.35, 45, 0),
    ("+40% sell all, stop -20%, 20m", 0.4, 1.0, 0.0, 0.2, 20, 0),
    ("+100% half, trail 30%, stop -10%, 90m", 1.0, 0.5, 0.3, 0.1, 90, 0),
    ("hold 90m, stop -50% (no target)", 3.0, 1.0, 0.0, 0.5, 90, 0),
]
NEED = 300            # signals needed before the verdict


def stats(rows, rule):
    xs = [x for x in (exits.sim(r["path"], *rule[1:]) for r in rows) if x is not None]
    if not xs:
        return "-", "-"
    return f"{sum(xs) / len(xs):+.1%}", f"{sum(x > 0 for x in xs) / len(xs):.0%}"


def write(src, dst):
    old, exits.STAKE = exits.STAKE, STAKE
    try:
        _write(src, dst)
    finally:
        exits.STAKE = old


def _write(src, dst):
    S = [json.loads(ln) for ln in open(src) if ln.strip()]
    buys = [s for s in S if s["side"] == "buy"]
    ok = sorted([s for s in buys if s.get("res") == "ok" and not s.get("ctl")], key=lambda s: s["t"])
    ctl = [s for s in buys if s.get("res") == "ok" and s.get("ctl")]
    mine = [s for s in buys if not s.get("ctl")]
    half = len(ok) // 2
    slips = sorted(s["slip"] for s in ok if s.get("slip"))
    L = ["# Copy-trade study — following 10 frozen wallets (paper, no trades)", "",
         f"- updated: {time.strftime('%Y-%m-%d %H:%M %Z')}",
         f"- signals (a followed wallet opens a new coin): **{len(mine)}** | with price path: **{len(ok)}** of {NEED} needed"
         f" | waiting ~95 min: {sum(s.get('res') is None for s in mine)} | no data: {sum(s.get('res') == 'nodata' for s in mine)}",
         f"- our entry = close of the minute they bought. Median price we pay vs theirs: "
         + (f"**{slips[len(slips) // 2] - 1:+.1%}**" if slips else "-"),
         f"- results are AFTER costs on a ${STAKE:.0f} trade (4% per side + network fees). Stop counted first when both hit in one minute.",
         "", "| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |", "|---|---|---|---|---|---|"]
    for r in RULES:
        a, w = stats(ok, r)
        L.append(f"| {r[0]} | **{a}** | {stats(ok[:half], r)[0]} | {stats(ok[half:], r)[0]} | {w} | {stats(ctl, r)[0]} (n={len(ctl)}) |")
    L += ["", "## Per wallet (exit plan 1)", "", "| wallet | signals | avg result | win rate |", "|---|---|---|---|"]
    for w in sorted({s["w"] for s in ok}):
        g = [s for s in ok if s["w"] == w]
        a, wr = stats(g, RULES[0])
        L.append(f"| {w[:6]}.. | {len(g)} | {a} | {wr} |")
    L += ["", f"Kill rule (fixed 2026-12-08): at {NEED} signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped."]
    open(dst, "w").write("\n".join(L) + "\n")


if __name__ == "__main__":
    a = sys.argv[1:]
    write(a[0] if a else os.path.join(HERE, "data", "signals.jsonl"), a[1] if len(a) > 1 else os.path.join(HERE, "data", "SUMMARY.md"))

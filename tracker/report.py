"""Writes SUMMARY.md from coins.jsonl: for each group of coins, how often +100% came before -35% (45 min).
Usage: python tracker/report.py [coins.jsonl] [SUMMARY.md]"""
from __future__ import annotations

import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
SOLD = ("creator_close", "creator_sold", "creator_close_position")


def num(x) -> float:
    try:
        return float(x)
    except (TypeError, ValueError):
        return 0.0


def dev_sold(c) -> bool:
    r = c["row"]
    st = r.get("creator_token_status")
    return st in SOLD or (st is not None and num(r.get("creator_balance_rate")) <= 0)


def smart(c) -> float:
    return num(c["row"].get("smart_degen_count")) + num(c["row"].get("renowned_count"))


GROUPS = [
    ("All coins", lambda c: True),
    ("mcap $3k-4k at first sight", lambda c: 3000 <= c["mc"] < 4000),
    ("mcap $4k-5k", lambda c: 4000 <= c["mc"] < 5000),
    ("mcap $5k-8k (bot does NOT buy)", lambda c: 5000 <= c["mc"] <= 8000),
    ("developer sold (bot rejects)", dev_sold),
    ("developer holding", lambda c: not dev_sold(c)),
    ("smart/KOL wallets = 0", lambda c: smart(c) < 1),
    ("smart/KOL wallets >= 1", lambda c: smart(c) >= 1),
    ("smart/KOL wallets >= 3", lambda c: smart(c) >= 3),
    ("top-10 holders > 35%", lambda c: num(c["row"].get("top_10_holder_rate")) > 0.35),
    ("bundlers > 30%", lambda c: num(c["row"].get("bundler_trader_amount_rate")) > 0.3),
    ("BOT-LIKE: <$5k + dev holding + smart>=1", lambda c: c["mc"] < 5000 and not dev_sold(c) and smart(c) >= 1),
    ("<$5k + dev SOLD + smart>=1", lambda c: c["mc"] < 5000 and dev_sold(c) and smart(c) >= 1),
]


def line(name, rows) -> str:
    k = len(rows)
    if not k:
        return f"| {name} | 0 | - | - | - | - |"
    two = sum(r["res"] == "2x" for r in rows)
    stop = sum(r["res"] in ("stop", "both_same_min") for r in rows)
    end = sorted(r.get("end_x") or 0 for r in rows)[k // 2]
    return f"| {name} | {k} | **{two} ({100 * two / k:.0f}%)** | {stop} ({100 * stop / k:.0f}%) | {k - two - stop} | {end:.2f}x |"


def table(rows) -> list[str]:
    out = ["| group | coins | +100% first | -35% first (or same minute) | neither (45 min) | median price after 45 min |",
           "|---|---|---|---|---|---|"]
    out += [line(n, [r for r in rows if f(r)]) for n, f in GROUPS]
    return out


def write(src: str, dst: str):
    coins = []
    with open(src) as f:
        for ln in f:
            if ln.strip():
                coins.append(json.loads(ln))
    scored = [c for c in coins if c.get("res") not in (None, "nodata")]
    pending = sum(c.get("res") is None for c in coins)
    nodata = sum(c.get("res") == "nodata" for c in coins)
    last24 = [c for c in scored if c["t"] >= time.time() - 86400]
    first = time.strftime("%Y-%m-%d %H:%M", time.localtime(min(c["t"] for c in coins))) if coins else "-"
    lines = [
        "# Coin tracker — what happens to coins in the bot's window",
        "",
        f"- updated: {time.strftime('%Y-%m-%d %H:%M %Z')} | tracking since {first}",
        f"- coins recorded: **{len(coins)}** | scored: **{len(scored)}** | waiting ~50 min to score: {pending} | no candle data: {nodata}",
        "- window: pump.fun coins aged 2-30 min, $3k-8k market cap, >=15 holders, >=$1.5k volume (bot's own scan + $5k-8k for comparison)",
        "- scoring: price at the minute the coin was first seen, then 1-minute candles for 45 min: did it hit +100% (bot's take-profit) "
        "or -35% (bot's stop) first? No fees included. Research only, no trades.",
        "",
        "## Last 24 hours",
        *table(last24),
        "",
        "## All time",
        *table(scored),
        "",
    ]
    with open(dst, "w") as f:
        f.write("\n".join(lines))


if __name__ == "__main__":
    a = sys.argv[1:]
    write(a[0] if a else os.path.join(HERE, "data", "coins.jsonl"), a[1] if len(a) > 1 else os.path.join(HERE, "data", "SUMMARY.md"))

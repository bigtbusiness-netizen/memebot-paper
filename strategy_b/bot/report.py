"""Writes SUMMARY.md and trades.csv from the SQLite store (for the GitHub state branch)."""
from __future__ import annotations

import csv
import os
import time

from .config import CFG
from .store import Store


def write_report(store: Store, out_dir: str, sol_usd: float = 0.0):
    os.makedirs(out_dir, exist_ok=True)
    snap = store.snapshot()
    pos = list(reversed(snap["positions"]))
    with store.lock:
        rows = [dict(r) for r in store.db.execute("SELECT * FROM positions ORDER BY id")]

    with open(os.path.join(out_dir, "trades.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "opened", "closed", "symbol", "mint", "status", "score", "entry_price_usd",
                    "last_price_usd", "sol_in", "sol_out", "pnl_sol", "pnl_pct", "tp_hits", "exit_reason", "signal"])
        for p in rows:
            pnl = p["sol_out"] - p["sol_in"] if p["status"] == "closed" else None
            w.writerow([
                p["id"], _t(p["opened_at"]), _t(p["closed_at"]), p["symbol"], p["mint"], p["status"],
                p["signal_score"], f"{p['entry_price_usd']:.6g}", f"{p['last_price_usd']:.6g}",
                f"{p['sol_in']:.4f}", f"{p['sol_out']:.4f}",
                "" if pnl is None else f"{pnl:+.4f}", "" if pnl is None else f"{pnl / p['sol_in'] * 100:+.1f}",
                p["tp_hits"], p["exit_reason"] or "", p["signal"] or "",
            ])

    v = CFG.strategy_version
    vstart = store.version_start(v)
    cur = [p for p in rows if vstart and p["opened_at"] >= vstart]
    old_rows = [p for p in rows if not (vstart and p["opened_at"] >= vstart)]
    lines = [
        "# Strategy B — paper results (simulated only)",
        "",
        f"- updated: {time.strftime('%Y-%m-%d %H:%M %Z')}",
        f"- stake: {CFG.position_size_sol} SOL/trade, costs: 3%/side + {CFG.fee_per_tx_sol} SOL/tx + "
        f"{CFG.account_rent_sol} SOL rent per buy",
        f"- universe: mcap ${CFG.min_fdv_usd:,.0f}–${CFG.max_fdv_usd:,.0f}, liquidity ≥ ${CFG.min_liquidity_usd:,.0f}, "
        f"age {CFG.min_age_minutes:.0f}m–{CFG.max_age_hours:.0f}h, score ≥ {CFG.signal_min_score} on "
        f"{CFG.signal_confirm_scans} scans",
        f"- {v}: copycat filter, exits checked every {CFG.exit_check_seconds}s, exit on "
        f"{CFG.liq_pull_pct:.0f}% liquidity pull",
        "",
        f"## {v} (current, since {_t(vstart) or 'next start'})",
        *_block(cur, sol_usd),
        "",
        "## before " + v,
        *_block(old_rows, sol_usd),
        "",
        "| # | opened | symbol | status | score | P&L % | exit |",
        "|---|---|---|---|---|---|---|",
    ]
    for p in reversed(pos[-30:]):
        pp = f"{(p['sol_out'] - p['sol_in']) / p['sol_in'] * 100:+.1f}%" if p["status"] == "closed" else (
            f"open ({(p['last_price_usd'] / p['entry_price_usd'] - 1) * 100:+.0f}%)")
        lines.append(f"| {p['id']} | {_t(p['opened_at'])} | {p['symbol']} | {p['status']} | {p['signal_score']} | "
                     f"{pp} | {p['exit_reason'] or ''} |")
    with open(os.path.join(out_dir, "SUMMARY.md"), "w") as f:
        f.write("\n".join(lines) + "\n")


def _block(rows, sol_usd) -> list[str]:
    closed = [p for p in rows if p["status"] == "closed"]
    opened = [p for p in rows if p["status"] == "open"]
    wins = [p for p in closed if p["sol_out"] > p["sol_in"]]
    pnl = sum(p["sol_out"] - p["sol_in"] for p in closed)
    usd = f" (~${pnl * sol_usd:+.2f})" if sol_usd else ""
    return [
        f"- closed trades: **{len(closed)}** | open: {len(opened)}",
        f"- win rate: **{(100 * len(wins) / len(closed)):.0f}%**" if closed else "- win rate: -",
        f"- realized P&L: **{pnl:+.4f} SOL**{usd} | per trade avg: "
        + (f"{pnl / len(closed) / CFG.position_size_sol * 100:+.1f}%" if closed else "-"),
    ]


def _t(ts) -> str:
    return time.strftime("%Y-%m-%d %H:%M", time.localtime(ts)) if ts else ""

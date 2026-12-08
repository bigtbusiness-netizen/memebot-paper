"""Copy-trade study (paper research only: no wallet, no trading).

Follows a FROZEN list of wallets (copytrade/wallets.json, picked on their past 30-day record) through GMGN's
smart-money and KOL trade feeds. Every time one of them opens a new position we log a signal, and ~95 min
later save the 1-minute price path from the minute of their buy. Our simulated entry is that minute's
CLOSE, i.e. after their own price impact and a realistic delay. Results: follow_report.py -> SUMMARY.md.

Env: GMGN_API_KEY, RUN_MINUTES (0 = forever), DATA_DIR (default copytrade/data).
"""
from __future__ import annotations

import json
import os
import signal
import sys
import time
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tracker"))
import tracker as T  # noqa: E402  (shared GMGN caller with rate-limit handling, and path())

DATA = os.environ.get("DATA_DIR") or os.path.join(HERE, "data")
FILE = os.path.join(DATA, "signals.jsonl")
POLL_S = 60
CONTROL_1_IN = 10
WALLETS = {w["wallet"] for w in json.load(open(os.path.join(HERE, "wallets.json")))["wallets"]}


def load() -> dict[str, dict]:
    out = {}
    if os.path.exists(FILE):
        for ln in open(FILE):
            if ln.strip():
                s = json.loads(ln)
                out[s["tx"]] = s
    return out


def save(sig: dict[str, dict]):
    os.makedirs(DATA, exist_ok=True)
    with open(FILE + ".tmp", "w") as f:
        for s in sorted(sig.values(), key=lambda s: s["t"]):
            f.write(json.dumps(s, separators=(",", ":")) + "\n")
    os.replace(FILE + ".tmp", FILE)


def parse(rows: list[dict], src: str, sig: dict[str, dict], wallets=None) -> int:
    """Pure: adds first-buy (open) and full-sell (close) events of followed wallets. Returns new buys."""
    wallets = WALLETS if wallets is None else wallets
    new = 0
    for x in rows:
        tx = x.get("transaction_hash")
        if not tx or tx in sig or x.get("is_open_or_close") != 1:
            continue
        side = x.get("side")
        if side not in ("buy", "sell"):
            continue
        ctl = x.get("maker") not in wallets
        if ctl and (side != "buy" or zlib.crc32(tx.encode()) % CONTROL_1_IN):
            continue  # control group: a 1-in-N sample of first buys by all OTHER feed wallets
        bt = x.get("base_token") or {}
        px = T.num(x.get("price_usd"))
        sig[tx] = {"tx": tx, "side": side, "w": x["maker"], "tok": x.get("base_address"), "sym": bt.get("symbol"),
                   "t": T.num(x.get("timestamp")), "px": px, "usd": round(T.num(x.get("amount_usd")), 2),
                   "mc": round(px * T.num(bt.get("total_supply"))), "src": src, "pad": bt.get("launchpad"),
                   "res": None if side == "buy" else "sell", "tries": 0, "ctl": ctl}
        new += side == "buy" and not ctl
    return new


def score_due(sig: dict[str, dict], budget_s: float) -> int:
    done, end = 0, time.time() + budget_s
    due = [s for s in sig.values() if s["res"] is None and time.time() - s["t"] >= T.SCORE_AFTER_MIN * 60]
    for s in sorted(due, key=lambda s: s["t"]):
        if time.time() >= end:
            break
        t0 = int(s["t"])
        try:
            j = T.gm(["market", "kline", "--chain", "sol", "--address", s["tok"], "--resolution", "1m",
                      "--from", str(t0 - 180), "--to", str(t0 + (T.PATH_MIN + 2) * 60)])
            kl = (j.get("list") or []) if isinstance(j, dict) else []
        except T.RateLimited:
            raise
        except Exception as e:  # noqa: BLE001
            s["tries"] += 1
            if s["tries"] >= 3:
                s.update(res="nodata", err=str(e)[:100])
            continue
        p = T.path(kl, s["t"])
        before = [k for k in kl if T.num(k["time"]) / 1000 <= s["t"]]
        if not p or not before:
            s["tries"] += 1
            if s["tries"] >= 3:
                s["res"] = "nodata"
            continue
        entry = T.num(sorted(before, key=lambda k: T.num(k["time"]))[-1]["close"])
        s.update(res="ok", entry=entry, slip=round(entry / s["px"], 4) if s["px"] else None, path=p)
        done += 1
    return done


def main():
    if not os.environ.get("GMGN_API_KEY"):
        raise SystemExit("GMGN_API_KEY is not set")
    run_min = float(os.environ.get("RUN_MINUTES") or 0)
    sig = load()
    signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(KeyboardInterrupt()))
    print(f"[copy] start: following {len(WALLETS)} wallets, {len(sig)} events on file", flush=True)
    started, last_poll, last_save = time.time(), 0.0, time.time()
    try:
        while not run_min or time.time() - started < run_min * 60:
            try:
                if time.time() - last_poll >= POLL_S:
                    last_poll = time.time()
                    n = 0
                    for src in ("smartmoney", "kol"):
                        j = T.gm(["track", src, "--chain", "sol", "--limit", "200"])
                        n += parse((j.get("list") or []) if isinstance(j, dict) else [], src, sig)
                    buys = [s for s in sig.values() if s["side"] == "buy" and not s.get("ctl")]
                    print(f"[poll] +{n} signals | {len(buys)} total | {sum(s['res'] is None for s in buys)} waiting", flush=True)
                k = score_due(sig, max(0.0, POLL_S - (time.time() - last_poll) - T.MIN_GAP_S))
                if k:
                    print(f"[score] {k} paths saved", flush=True)
            except T.RateLimited as e:
                print(f"[rate] limited: {e}", flush=True)
            except Exception as e:  # noqa: BLE001
                print(f"[error] {str(e)[:200]}", flush=True)
                time.sleep(10)
            if time.time() - last_save > 120:
                save(sig)
                last_save = time.time()
            time.sleep(max(0.0, min(5.0, POLL_S - (time.time() - last_poll))))
    except KeyboardInterrupt:
        print("[copy] stopping (signal)", flush=True)
    finally:
        save(sig)
        print(f"[copy] stop: {T.STATS}", flush=True)


if __name__ == "__main__":
    main()

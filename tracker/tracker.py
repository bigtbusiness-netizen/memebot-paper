"""24/7 coin tracker (paper research only: no wallet, no trading).

Records every coin that enters the main bot's scan window (pump.fun, age 2-30 min, $3k-8k mcap, same server
filters as demo.py), then ~50 min later scores it with 1-minute candles from the moment it was first seen:
did it reach +100% (the bot's TP1) or -35% (the bot's stop) first within 45 minutes?

The full GMGN row is stored, so any filter idea can be tested later against real outcomes (see report.py).
Uses GMGN's public read-only demo key so it never touches the main bot's key budget.

Env: GMGN_API_KEY, RUN_MINUTES (0 = forever), DATA_DIR (default tracker/data).
"""
from __future__ import annotations

import json
import os
import signal
import subprocess
import time

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.environ.get("DATA_DIR") or os.path.join(HERE, "data")
COINS = os.path.join(DATA, "coins.jsonl")
CLI = os.environ.get("GMGN_CLI", "gmgn-cli")

SCAN_EVERY_S = 90          # one trenches call per 90 s
MIN_GAP_S = 5              # never two GMGN calls closer than this
RATE_COOLDOWN_S = 330      # GMGN bans a key ~5 min on overuse; calls during the ban extend it
PATH_MIN = 90              # minute-by-minute price path saved for exit-rule tests
SCORE_AFTER_MIN = 95       # candles needed up to first-seen + PATH_MIN, plus a margin
HORIZON_MIN = 45           # same as the bot's time stop
TP_X, STOP_X = 2.0, 0.65   # bot's TP1 (+100%) and stop (-35%)
MAX_SCORE_TRIES = 3
WINDOW = dict(min_age="2m", max_age="30m", min_mcap=3000, max_mcap=8000, min_holders=15, min_vol24=1500)

_last_call = 0.0
_cool_until = 0.0
STATS = {"calls": 0, "errors": 0, "rate_limited": 0, "new": 0, "scored": 0}


class RateLimited(Exception):
    pass


def gm(args: list[str]) -> dict:
    global _last_call
    wait = max(_cool_until, _last_call + MIN_GAP_S) - time.time()
    if wait > 0:
        time.sleep(wait)
    _last_call = time.time()
    STATS["calls"] += 1
    p = subprocess.run([CLI, *args, "--raw"], capture_output=True, text=True, timeout=40)
    return _parse(p.returncode, p.stdout or "", p.stderr or "")


def _parse(rc: int, stdout: str, stderr: str) -> dict:
    """Rate limits are only looked for when the call FAILED: a good kline reply can contain '429' in its
    prices, and treating that as a ban froze scoring on the first such coin (bug in the first version)."""
    global _cool_until
    if rc == 0 and stdout.lstrip().startswith(("{", "[")):
        try:
            return json.loads(stdout)
        except ValueError:
            pass
    out = stderr + stdout
    if "RATE_LIMIT" in out or "429" in out[:300]:
        STATS["rate_limited"] += 1
        _cool_until = time.time() + RATE_COOLDOWN_S
        raise RateLimited(out[:120])
    STATS["errors"] += 1
    raise RuntimeError(f"gmgn failed rc={rc}: {out[:160]}")


def num(x) -> float:
    try:
        return float(x)
    except (TypeError, ValueError):
        return 0.0


def load() -> dict[str, dict]:
    coins = {}
    if os.path.exists(COINS):
        with open(COINS) as f:
            for line in f:
                line = line.strip()
                if line:
                    c = json.loads(line)
                    coins[c["mint"]] = c
    return coins


def save(coins: dict[str, dict]):
    os.makedirs(DATA, exist_ok=True)
    tmp = COINS + ".tmp"
    with open(tmp, "w") as f:
        for c in sorted(coins.values(), key=lambda c: c["t"]):
            f.write(json.dumps(c, separators=(",", ":")) + "\n")
    os.replace(tmp, COINS)


def scan(coins: dict[str, dict]) -> int:
    d = gm(["market", "trenches", "--chain", "sol", "--type", "new_creation", "--type", "near_completion",
            "--limit", "80", "--min-created", WINDOW["min_age"], "--max-created", WINDOW["max_age"],
            "--min-marketcap", str(WINDOW["min_mcap"]), "--max-marketcap", str(WINDOW["max_mcap"]),
            "--min-holder-count", str(WINDOW["min_holders"]), "--min-volume-24h", str(WINDOW["min_vol24"])])
    rows = (d.get("new_creation") or []) + (d.get("pump") or d.get("near_completion") or []) if isinstance(d, dict) else []
    new = 0
    now = time.time()
    for r in rows:
        m = r.get("address") if isinstance(r, dict) else None
        if not m or m in coins:
            continue
        snap = {k: v for k, v in r.items() if isinstance(v, (int, float, str, bool)) or v is None}
        coins[m] = {"mint": m, "sym": r.get("symbol"), "t": now,
                    "mc": num(r.get("usd_market_cap") or r.get("market_cap")),
                    "res": None, "tries": 0, "row": snap}
        new += 1
    STATS["new"] += new
    return new


def outcome(candles: list[dict], t0: float) -> dict:
    """Pure function: which of +100% / -35% came first within HORIZON_MIN after t0 (seconds)."""
    c = sorted(candles, key=lambda k: num(k.get("time")))
    before = [k for k in c if num(k["time"]) / 1000 <= t0]
    after = [k for k in c if t0 < num(k["time"]) / 1000 <= t0 + HORIZON_MIN * 60]
    if not after:
        return {"res": "nodata"}
    entry = num(before[-1]["close"]) if before else num(after[0]["open"])
    if entry <= 0:
        return {"res": "nodata"}
    res, hi, lo, mins = "neither", 1.0, 1.0, None
    for k in after:
        hx, lx = num(k["high"]) / entry, num(k["low"]) / entry
        hi, lo = max(hi, hx), min(lo, lx)
        if res == "neither":
            if hx >= TP_X and lx <= STOP_X:
                res = "both_same_min"
            elif lx <= STOP_X:
                res = "stop"
            elif hx >= TP_X:
                res = "2x"
            if res != "neither":
                mins = round((num(k["time"]) / 1000 - t0) / 60, 1)
    return {"res": res, "mins": mins, "max_x": round(hi, 3), "min_x": round(lo, 3),
            "end_x": round(num(after[-1]["close"]) / entry, 3)}


def path(candles: list[dict], t0: float) -> list[list[float]]:
    """[minute after first sight, high, low, close] as multiples of the first-sight price, up to PATH_MIN."""
    c = sorted(candles, key=lambda k: num(k.get("time")))
    before = [k for k in c if num(k["time"]) / 1000 <= t0]
    after = [k for k in c if t0 < num(k["time"]) / 1000 <= t0 + PATH_MIN * 60]
    if not after:
        return []
    entry = num(before[-1]["close"]) if before else num(after[0]["open"])
    if entry <= 0:
        return []
    return [[round((num(k["time"]) / 1000 - t0) / 60, 2), round(num(k["high"]) / entry, 4),
             round(num(k["low"]) / entry, 4), round(num(k["close"]) / entry, 4)] for k in after]


def score_due(coins: dict[str, dict], budget_s: float) -> int:
    done, end = 0, time.time() + budget_s
    due = [c for c in coins.values() if c["res"] is None and time.time() - c["t"] >= SCORE_AFTER_MIN * 60]
    for c in sorted(due, key=lambda c: c["t"]):
        if time.time() >= end:
            break
        t0 = int(c["t"])
        try:
            j = gm(["market", "kline", "--chain", "sol", "--address", c["mint"], "--resolution", "1m",
                    "--from", str(t0 - 120), "--to", str(t0 + (PATH_MIN + 2) * 60)])
            kl = (j.get("list") or []) if isinstance(j, dict) else []
            o = outcome(kl, c["t"])
            if o["res"] != "nodata":
                o["path"] = path(kl, c["t"])
        except RateLimited:
            raise
        except Exception as e:  # noqa: BLE001
            c["tries"] += 1
            if c["tries"] >= MAX_SCORE_TRIES:
                c.update(res="nodata", err=str(e)[:100])
            continue
        if o["res"] == "nodata":
            c["tries"] += 1
            if c["tries"] < MAX_SCORE_TRIES:
                continue
        c.update(o)
        done += 1
    STATS["scored"] += done
    return done


def main():
    if not os.environ.get("GMGN_API_KEY"):
        raise SystemExit("GMGN_API_KEY is not set")
    run_min = float(os.environ.get("RUN_MINUTES") or 0)
    started = time.time()
    coins = load()
    signal.signal(signal.SIGTERM, lambda *_: (_ for _ in ()).throw(KeyboardInterrupt()))
    try:
        _loop(coins, run_min, started)
    except KeyboardInterrupt:
        print("[tracker] stopping (signal)", flush=True)
    finally:
        save(coins)
        print(f"[tracker] stop: {STATS}", flush=True)


def _loop(coins, run_min, started):
    print(f"[tracker] start: {len(coins)} coins on file, run {run_min or 'forever'} min", flush=True)
    last_scan, last_save = 0.0, time.time()
    while not run_min or time.time() - started < run_min * 60:
        try:
            if time.time() - last_scan >= SCAN_EVERY_S:
                last_scan = time.time()
                n = scan(coins)
                pend = sum(1 for c in coins.values() if c["res"] is None)
                print(f"[scan] +{n} new | {len(coins)} total | {pend} waiting to be scored", flush=True)
            # spend the time between scans scoring due coins
            k = score_due(coins, max(0.0, SCAN_EVERY_S - (time.time() - last_scan) - MIN_GAP_S))
            if k:
                print(f"[score] {k} scored", flush=True)
        except RateLimited as e:
            print(f"[rate] limited, cooling {RATE_COOLDOWN_S}s: {e}", flush=True)
        except Exception as e:  # noqa: BLE001
            print(f"[error] {str(e)[:200]}", flush=True)
            time.sleep(10)
        if time.time() - last_save > 120:
            save(coins)
            last_save = time.time()
        time.sleep(max(0.0, min(5.0, SCAN_EVERY_S - (time.time() - last_scan))))


if __name__ == "__main__":
    main()

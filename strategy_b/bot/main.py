"""Strategy B entry point:  python -m bot.main  [--once]
Locally: loop forever + dashboard. On GitHub Actions: runs RUN_MINUTES, writes reports to STATE_DIR,
open positions persist in the SQLite DB between runs (the workflow restores it)."""
from __future__ import annotations

import os
import signal
import sys
import time
import traceback

import httpx

from .config import CFG
from .executor import make_executor, sol_usd
from .gmgn import Gmgn
from .report import write_report
from .safety import Safety
from .scanner import Scanner
from .signals import Signals
from .store import Store
from .strategy import Strategy

STOP = {"flag": False}


def main():
    once = "--once" in sys.argv
    on_ci = bool(os.environ.get("GITHUB_ACTIONS"))
    if not os.environ.get("GMGN_API_KEY"):
        raise SystemExit("GMGN_API_KEY is not set")
    signal.signal(signal.SIGTERM, lambda *_: STOP.update(flag=True))

    client = httpx.Client(headers={"User-Agent": "meme-bot/0.3"}, follow_redirects=True)
    gm = Gmgn()
    store = Store(CFG.db_path)
    ex = make_executor(client)
    strat = Strategy(Scanner(client, gm), Safety(gm), Signals(), ex, store)

    if ex.mode == "live":
        print("\n!!! LIVE TRADING with wallet", ex.pub, "- real SOL will be spent. Ctrl+C within 10s to abort.\n")
        time.sleep(10)

    if not once and not on_ci:
        from .dashboard import serve

        def state():
            snap = store.snapshot()
            snap.update(mode=ex.mode, open=len(store.open_positions()),
                        balance=store.paper_balance(CFG.paper_start_sol) if ex.mode == "paper" else None,
                        **strat.status)
            return snap

        serve(CFG.dashboard_port, state)

    store.event("START", f"strategy B (gmgn) mode={ex.mode} size={CFG.position_size_sol} SOL "
                         f"min_score={CFG.signal_min_score} confirm={CFG.signal_confirm_scans}"
                         f"{' run=%dm' % CFG.run_minutes if CFG.run_minutes else ''}")
    strat.ensure_marker()
    started, last_report, last_scan, n = time.time(), 0.0, 0.0, 0
    while not STOP["flag"]:
        tick = time.time()
        try:
            # exits every EXIT_CHECK_SECONDS (DexScreener prices, free); new-coin scans every LOOP_SECONDS (GMGN)
            strat.manage_exits()
            if tick - last_scan >= CFG.loop_seconds:
                last_scan = tick
                strat.look_for_entries()
                n += 1
            strat.status["last_cycle"] = time.time()
        except Exception as e:  # noqa: BLE001
            store.event("ERROR", f"cycle crashed: {str(e)[:200]}")
            if "rate" not in str(e).lower():
                traceback.print_exc()
        if CFG.state_dir and time.time() - last_report > 300:
            _report(store, client)
            last_report = time.time()
        if once or (CFG.run_minutes and time.time() - started > CFG.run_minutes * 60):
            break
        while not STOP["flag"] and time.time() - tick < CFG.exit_check_seconds:
            time.sleep(1)

    store.event("STOP", f"after {n} cycles, {(time.time() - started) / 60:.0f}m | gmgn calls {gm.calls} errors {gm.errors} rate-limited {gm.rate_limited}")
    if CFG.state_dir:
        _report(store, client)


def _report(store, client):
    try:
        su = sol_usd(client)
    except Exception:  # noqa: BLE001
        su = 0.0
    try:
        write_report(store, CFG.state_dir, su)
    except Exception as e:  # noqa: BLE001
        print(f"[report] failed: {e}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nstopped")

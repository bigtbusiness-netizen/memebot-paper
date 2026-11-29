"""Strategy B decision loop (GMGN data).
Entries need: universe filters -> GMGN row safety -> order-flow score confirmed on N scans -> GMGN security.
"""
from __future__ import annotations

import time

from .config import CFG
from .safety import Safety, row_ok
from .scanner import Market, Scanner
from .signals import Signals
from .store import Store


class Strategy:
    def __init__(self, scanner: Scanner, safety: Safety, signals: Signals, executor, store: Store):
        self.sc, self.safe, self.sig, self.ex, self.st = scanner, safety, signals, executor, store
        self.ladder = CFG.ladder()
        self.status = {"last_cycle": None, "candidates": 0, "watching": 0, "halted": ""}
        self.rejected: set[str] = set()  # failed security once: don't re-check every scan
        self.liq_high: dict[str, float] = {}  # mint -> highest liquidity seen while holding

    def cycle(self, allow_entries: bool = True):
        self.manage_exits()
        if allow_entries:
            self.look_for_entries()
        self.status["last_cycle"] = time.time()

    def ensure_marker(self):
        v = CFG.strategy_version
        if self.st.version_start(v) is None:
            self.st.event("MARKER", f"{v} started: copycat filter, {CFG.exit_check_seconds}s exit checks, "
                                    f"exit on {CFG.liq_pull_pct:.0f}% liquidity pull", symbol=v)

    # ================= exits =================
    def manage_exits(self):
        held = set()
        for p in self.st.open_positions():
            held.add(p["mint"])
            price, src, liq = self.sc.price(p["mint"])
            if price <= 0:
                self.st.event("WARN", "no price from gmgn or dexscreener - holding", p["mint"], p["symbol"])
                continue
            if liq is not None:
                hi = max(self.liq_high.get(p["mint"], 0.0), liq)
                self.liq_high[p["mint"]] = hi
                if hi > 0 and liq < hi * (1 - CFG.liq_pull_pct / 100):
                    self.st.update_position(p["id"], last_price_usd=price)
                    self._sell(p, 1.0, price, f"liquidity pulled ({(1 - liq / hi) * 100:.0f}% off high, "
                                              f"{(price / p['entry_price_usd'] - 1) * 100:+.0f}%)")
                    continue
            peak = max(p["peak_price_usd"], price)
            self.st.update_position(p["id"], last_price_usd=price, peak_price_usd=peak)
            gain = (price / p["entry_price_usd"] - 1) * 100
            from_peak = (1 - price / peak) * 100
            age = (time.time() - p["opened_at"]) / 60

            if gain <= -CFG.stop_loss_pct:
                self._sell(p, 1.0, price, f"stop loss {gain:+.0f}%")
            elif p["tp_hits"] > 0 and from_peak >= CFG.trailing_stop_pct:
                self._sell(p, 1.0, price, f"trailing stop ({from_peak:.0f}% off peak, {gain:+.0f}%)")
            elif p["tp_hits"] == 0 and age >= CFG.time_stop_minutes:
                self._sell(p, 1.0, price, f"time stop {age:.0f}m ({gain:+.0f}%)")
            elif p["tp_hits"] < len(self.ladder):
                level, frac = self.ladder[p["tp_hits"]]
                if gain >= level:
                    self._sell(p, frac, price, f"TP{p['tp_hits'] + 1} +{level:.0f}% ({gain:+.0f}%)", tp=True)
        for k in list(self.liq_high):
            if k not in held:
                del self.liq_high[k]

    def _sell(self, p, frac: float, price: float, reason: str, tp: bool = False):
        qty = p["tokens_left"] * frac
        f = self.ex.sell(p["mint"], qty, price)
        if not f.ok:
            self.st.event("ERROR", f"sell failed: {f.error}", p["mint"], p["symbol"])
            return
        left = p["tokens_left"] - f.tokens
        sol_out = p["sol_out"] + f.sol
        upd = {"tokens_left": left, "sol_out": sol_out}
        if tp:
            upd["tp_hits"] = p["tp_hits"] + 1
        closed = left <= p["tokens"] * 0.001
        if closed:
            upd.update(status="closed", closed_at=time.time(), exit_reason=reason)
        self.st.update_position(p["id"], **upd)
        pnl = sol_out - p["sol_in"]
        self.st.event(
            "SELL", f"{reason} | +{f.sol:.4f} SOL{' | CLOSED pnl %+.4f SOL' % pnl if closed else ''}",
            p["mint"], p["symbol"], {"sig": f.sig},
        )

    # ================= entries =================
    def look_for_entries(self):
        open_n = len(self.st.open_positions())
        today = self.st.realized_today()
        if today <= -CFG.max_daily_loss_sol:
            if not self.status["halted"]:
                self.st.event("HALT", f"daily loss limit hit ({today:.3f} SOL) - no new entries today")
            self.status["halted"] = f"daily loss {today:.3f} SOL"
            return
        self.status["halted"] = ""
        if self.ex.mode == "paper" and self.st.paper_balance(CFG.paper_start_sol) < CFG.position_size_sol:
            return

        mk = self.sc.scan()  # scored every scan, even when full, so confirmation streaks stay real
        self.sig.prune(set(mk))
        self.status["candidates"] = len(mk)

        # copycats: for each ticker only the biggest coin in this scan is eligible
        biggest: dict[str, float] = {}
        for m in mk.values():
            k = m.symbol.strip().lower()
            biggest[k] = max(biggest.get(k, 0.0), m.fdv)
        since = time.time() - CFG.symbol_cooldown_hours * 3600

        scored, seen, why_out = [], [], {}
        for m in mk.values():
            if m.mint in self.rejected or self.st.ever_traded(m.mint):
                continue
            k = m.symbol.strip().lower()
            if m.fdv < biggest.get(k, 0.0) or m.g("twitter_dup") > CFG.max_twitter_dup \
                    or self.st.traded_symbol_since(m.symbol.strip(), since):
                why_out["copycat"] = why_out.get("copycat", 0) + 1
                continue
            if not self._market_ok(m):
                why_out["filters"] = why_out.get("filters", 0) + 1
                continue
            ok, why = row_ok(m)
            if not ok:
                why_out["safety"] = why_out.get("safety", 0) + 1
                continue
            r = self.sig.score(m)
            seen.append((r["score"], m.symbol, r["streak"]))
            if r["confirmed"]:
                scored.append((r["score"], m, r))
        scored.sort(key=lambda x: -x[0])
        seen.sort(reverse=True)
        self.status["watching"] = len(seen)
        print(f"[scan] {len(mk)} trending, {len(seen)} pass filters+safety ({why_out}), top: "
              + ", ".join(f"{s}:{sc}({st})" for sc, s, st in seen[:5]), flush=True)

        for _, m, r in scored:
            if open_n >= CFG.max_open_positions:
                break
            ok, why = self.safe.check(m.mint)
            if not ok:
                self.st.event("SKIP", f"{why} | {self.sig.summary(r)}", m.mint, m.symbol)
                if "unavailable" not in why:
                    self.rejected.add(m.mint)
                continue
            if self._buy(m, r):
                open_n += 1

    def _market_ok(self, m: Market) -> bool:
        if m.liquidity_usd is None:
            if not CFG.allow_bonding_curve:
                return False
        elif m.liquidity_usd < CFG.min_liquidity_usd:
            return False
        return (
            CFG.min_fdv_usd <= m.fdv <= CFG.max_fdv_usd
            and CFG.min_age_minutes <= m.age_min <= CFG.max_age_hours * 60
            and m.vol_m5 >= CFG.min_vol_m5_usd
            and m.buy_sell_ratio >= CFG.min_buy_sell_ratio_m5
            and m.price_usd > 0
        )

    def _buy(self, m: Market, r: dict) -> bool:
        f = self.ex.buy(m, CFG.position_size_sol)
        if not f.ok:
            self.st.event("ERROR", f"buy failed: {f.error}", m.mint, m.symbol)
            return False
        self.st.open_position(
            mint=m.mint, symbol=m.symbol, mode=self.ex.mode, entry_price_usd=f.price_usd,
            sol_in=f.sol, tokens=f.tokens, signal_score=r["score"], signal=self.sig.summary(r),
            entry_sig=f.sig,
        )
        self.st.event(
            "BUY",
            f"{f.sol:.3f} SOL @ ${f.price_usd:.8g} | mcap ${m.fdv:,.0f} liq ${m.liquidity_usd or 0:,.0f} "
            f"| smart {int(m.g('smart_degen_count'))} kol {int(m.g('renowned_count'))} | {self.sig.summary(r)}",
            m.mint, m.symbol, {"sig": f.sig, "signal": r},
        )
        return True

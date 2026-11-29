"""Offline tests for strategy B: GMGN row safety, signal scoring, paper cost math."""
import types

from bot.config import CFG
from bot.executor import PaperExecutor
from bot.safety import row_ok
from bot.scanner import Scanner
from bot.signals import Signals

ROW = {"address": "Mint111", "symbol": "TST", "name": "Test", "price": 1e-4, "liquidity": 30000,
       "market_cap": 150000, "volume": 20000, "buys": 300, "sells": 100, "creation_timestamp": 0,
       "price_change_percent5m": 8, "price_change_percent1h": 60, "renounced_mint": 1,
       "renounced_freeze_account": 1, "is_honeypot": 0, "rug_ratio": 0, "bundler_rate": 0.05,
       "top_10_holder_rate": 0.15, "entrapment_ratio": 0, "bot_degen_rate": 0.3, "dev_team_hold_rate": 0,
       "smart_degen_count": 2, "renowned_count": 1}


def mk(**kw):
    return Scanner._parse({**ROW, **kw}, {"volume": 60000})


def test_row_safety():
    assert row_ok(mk())[0]
    assert not row_ok(mk(is_honeypot=1))[0]
    assert not row_ok(mk(renounced_freeze_account=0))[0]
    assert not row_ok(mk(bundler_rate=0.5))[0]
    assert not row_ok(mk(top_10_holder_rate=0.6))[0]
    assert not row_ok(mk(is_wash_trading=True))[0]


def test_signal_needs_two_scans():
    s = Signals()
    r1 = s.score(mk())
    assert r1["score"] >= CFG.signal_min_score and not r1["confirmed"]
    assert s.score(mk())["confirmed"]


def test_chasing_penalty():
    s = Signals()
    assert s.score(mk(price_change_percent5m=60))["parts"]["chasing"] == -15


def test_paper_costs(monkeypatch):
    import bot.executor as ex
    monkeypatch.setattr(ex, "sol_usd", lambda c: 100.0)
    p = PaperExecutor(None)
    m = types.SimpleNamespace(price_usd=1.0)
    b = p.buy(m, 0.1)
    h = p._haircut()
    assert abs(b.tokens - (0.1 - CFG.fee_per_tx_sol - CFG.account_rent_sol) * 100 * (1 - h)) < 1e-9
    s = p.sell("x", b.tokens, 1.0)  # flat price round trip must lose money
    assert s.sol < 0.1 and abs(s.sol - (b.tokens * (1 - h) / 100 - CFG.fee_per_tx_sol)) < 1e-12


def test_rate_limit_stops_all_calls(monkeypatch):
    import subprocess
    import pytest
    from bot import gmgn
    calls = []

    def fake_run(*a, **k):
        calls.append(1)
        return subprocess.CompletedProcess(a, 1, "", "HTTP 429 error=RATE_LIMIT_BANNED")
    monkeypatch.setattr(gmgn.subprocess, "run", fake_run)
    g = gmgn.Gmgn(min_gap_s=0)
    with pytest.raises(gmgn.GmgnError):
        g.call("market", "trending")
    with pytest.raises(gmgn.GmgnError, match="cooldown"):
        g.call("market", "trending")
    assert len(calls) == 1  # no retry, and nothing sent during the cooldown


class FakeStore:
    def __init__(self, traded_symbols=()):
        self.events, self.sold, self.traded = [], [], set(s.lower() for s in traded_symbols)
        self.pos = []

    def open_positions(self): return self.pos
    def realized_today(self): return 0.0
    def paper_balance(self, s): return 10.0
    def ever_traded(self, m): return False
    def traded_symbol_since(self, s, t): return s.lower() in self.traded
    def event(self, *a, **k): self.events.append(a)
    def update_position(self, pid, **kw):
        for p in self.pos:
            if p["id"] == pid: p.update(kw)


def strat_with(rows, store, prices=None):
    from bot.strategy import Strategy
    sc = types.SimpleNamespace(scan=lambda: {m.mint: m for m in rows}, price=lambda mint: prices[mint])
    safe = types.SimpleNamespace(check=lambda mint: (True, "ok"))
    bought = []
    ex = types.SimpleNamespace(mode="paper",
                               buy=lambda m, sol: (bought.append(m.symbol), types.SimpleNamespace(
                                   ok=True, sol=sol, tokens=1.0, price_usd=m.price_usd, sig="p"))[1],
                               sell=lambda mint, q, px: types.SimpleNamespace(ok=True, tokens=q, sol=0.05, sig="p"))
    store.open_position = lambda **kw: None
    return Strategy(sc, safe, Signals(), ex, store), bought


def test_copycat_only_biggest_ticker_and_symbol_cooldown():
    import time as _t
    fresh = dict(creation_timestamp=_t.time() - 1800)  # 30 min old: inside the age window
    big = mk(address="BIG", symbol="KAREN", market_cap=400000, **fresh)
    small = mk(address="SMALL", symbol="karen", market_cap=150000, **fresh)
    other = mk(address="OTH", symbol="OTHER", **fresh)
    dup = mk(address="DUP", symbol="DUPX", twitter_dup=5, **fresh)
    s, bought = strat_with([big, small, other, dup], FakeStore(traded_symbols=["OTHER"]))
    s.look_for_entries(); s.look_for_entries()  # 2 scans to confirm
    assert bought == ["KAREN"]


def test_liquidity_pull_exits():
    import time as _t
    st = FakeStore()
    st.pos = [{"id": 1, "mint": "M", "symbol": "X", "entry_price_usd": 1.0, "peak_price_usd": 1.0,
               "opened_at": _t.time(), "tp_hits": 0, "tokens": 1.0, "tokens_left": 1.0, "sol_in": 0.1, "sol_out": 0.0}]
    prices = {"M": (1.05, "dexscreener", 50000.0)}
    s, _ = strat_with([], st, prices)
    s.manage_exits()
    assert st.pos[0].get("status") is None
    prices["M"] = (0.95, "dexscreener", 30000.0)  # liquidity -40% from high
    s.manage_exits()
    assert st.pos[0]["status"] == "closed" and "liquidity pulled" in st.pos[0]["exit_reason"]

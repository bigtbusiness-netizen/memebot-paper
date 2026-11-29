"""Strategy B universe from GMGN trending (5m + 1h), prices from GMGN token info, DexScreener fallback."""
from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Optional

import httpx

from .config import CFG
from .gmgn import Gmgn, GmgnError


def _n(x, d=0.0) -> float:
    try:
        return float(x)
    except (TypeError, ValueError):
        return d


@dataclass
class Market:
    mint: str
    symbol: str
    name: str
    dex: str
    pair: str
    price_usd: float
    liquidity_usd: Optional[float]
    fdv: float
    age_min: float
    vol_m5: float
    vol_h1: float
    buys_m5: int
    sells_m5: int
    chg_m5: float
    chg_h1: float
    socials: list
    raw: dict = field(default_factory=dict, repr=False)  # full GMGN row (safety + smart money fields)

    @property
    def buy_sell_ratio(self) -> float:
        return self.buys_m5 / max(self.sells_m5, 1)

    def g(self, k: str, d: float = 0.0) -> float:
        return _n(self.raw.get(k), d)


class Scanner:
    def __init__(self, client: httpx.Client, gm: Gmgn):
        self.c = client
        self.gm = gm
        self._last: dict[str, Market] = {}
        self._h1: dict = {}
        self._h1_at = 0.0

    def scan(self) -> dict[str, Market]:
        """One 5m call (flow) + one 1h call (baseline volume). Returns mint -> Market."""
        flt = dict(min_liquidity=CFG.min_liquidity_usd, min_marketcap=CFG.min_fdv_usd, max_marketcap=CFG.max_fdv_usd)
        rows5 = self.gm.trending("5m", 100, **flt)
        if time.time() - self._h1_at > 300:  # 1h baseline changes slowly: refresh every 5 min
            try:
                self._h1 = {r.get("address"): r for r in self.gm.trending("1h", 100, **flt)}
                self._h1_at = time.time()
            except GmgnError as e:
                print(f"[scanner] 1h trending failed, keeping last: {e}")
        rows1 = self._h1
        out = {}
        for r in rows5:
            if r.get("chain", "sol") != "sol" or not r.get("address"):
                continue
            m = self._parse(r, rows1.get(r["address"]))
            out[m.mint] = m
        self._last.update(out)
        return out

    @staticmethod
    def _parse(r: dict, r1: Optional[dict]) -> Market:
        created = _n(r.get("creation_timestamp") or r.get("open_timestamp"), time.time())
        vol_h1 = _n(r1.get("volume")) if r1 else 0.0
        socials = [r.get(k) for k in ("twitter_username", "website", "telegram") if r.get(k)]
        return Market(
            mint=r["address"], symbol=r.get("symbol", "?"), name=r.get("name", "?"),
            dex=r.get("exchange", "?"), pair="", price_usd=_n(r.get("price")),
            liquidity_usd=_n(r.get("liquidity")) or None, fdv=_n(r.get("market_cap")),
            age_min=(time.time() - created) / 60, vol_m5=_n(r.get("volume")), vol_h1=vol_h1,
            buys_m5=int(_n(r.get("buys"))), sells_m5=int(_n(r.get("sells"))),
            chg_m5=_n(r.get("price_change_percent5m")), chg_h1=_n(r.get("price_change_percent1h")),
            socials=socials, raw=r,
        )

    def price(self, mint: str) -> tuple[float, str, float | None]:
        """Live price for an open position: DexScreener first (free, saves the shared GMGN budget),
        GMGN token info only as fallback."""
        try:
            r = self.c.get(f"https://api.dexscreener.com/latest/dex/tokens/{mint}", timeout=10)
            pairs = [p for p in (r.json().get("pairs") or []) if p.get("chainId") == "solana"]
            best = max(pairs, key=lambda p: (p.get("liquidity") or {}).get("usd") or 0)
            if float(best["priceUsd"]) > 0:
                liq = (best.get("liquidity") or {}).get("usd")
                return float(best["priceUsd"]), "dexscreener", float(liq) if liq is not None else None
        except Exception:  # noqa: BLE001
            pass
        try:
            j = self.gm.token_info(mint)
            p = _n((j.get("price") or {}).get("price")) if isinstance(j.get("price"), dict) else _n(j.get("price"))
            if p > 0:
                return p, "gmgn", None
        except GmgnError as e:
            print(f"[scanner] gmgn price failed for {mint[:6]}: {e}")
        return 0.0, "none", None

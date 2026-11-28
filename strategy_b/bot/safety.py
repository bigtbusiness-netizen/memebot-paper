"""Rug filters from GMGN data. Stage 1 uses fields already in the trending row (free);
stage 2 calls `token security` once, right before a buy. Fails closed."""
from __future__ import annotations

from .config import CFG
from .gmgn import Gmgn, GmgnError
from .scanner import Market, _n


def row_ok(m: Market) -> tuple[bool, str]:
    r = m.raw
    if _n(r.get("is_honeypot")) > 0:
        return False, "honeypot"
    if not (_n(r.get("renounced_mint")) and _n(r.get("renounced_freeze_account"))):
        return False, "mint/freeze not renounced"
    if r.get("is_wash_trading"):
        return False, "wash trading"
    checks = [
        ("rug_ratio", CFG.max_rug_ratio, "rug ratio"),
        ("bundler_rate", CFG.max_bundler_rate, "bundlers"),
        ("top_10_holder_rate", CFG.max_top10, "top10 holders"),
        ("entrapment_ratio", CFG.max_entrapment, "entrapment"),
        ("bot_degen_rate", CFG.max_bot_rate, "bot traders"),
        ("dev_team_hold_rate", CFG.max_dev_hold, "dev holding"),
    ]
    for key, lim, label in checks:
        v = _n(r.get(key))
        if v > lim:
            return False, f"{label} {v:.0%} > {lim:.0%}"
    return True, "ok"


class Safety:
    def __init__(self, gm: Gmgn):
        self.gm = gm
        self._cache: dict[str, tuple[bool, str]] = {}

    def check(self, mint: str) -> tuple[bool, str]:
        if mint in self._cache:
            return self._cache[mint]
        try:
            s = self.gm.token_security(mint)
        except GmgnError as e:
            return False, f"security unavailable ({e})"  # not cached: retry next scan
        if s.get("is_honeypot") or _n(s.get("honeypot")) > 0 or _n(s.get("can_not_sell")) > 0:
            res = (False, "security: honeypot / cannot sell")
        elif _n(s.get("sell_tax")) > 0.05 or _n(s.get("buy_tax")) > 0.05:
            res = (False, "security: tax > 5%")
        elif _n(s.get("rug_ratio")) > CFG.max_rug_ratio:
            res = (False, f"security: rug ratio {_n(s.get('rug_ratio')):.2f}")
        else:
            res = (True, "ok")
        self._cache[mint] = res
        return res

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import follow as C  # noqa: E402
import follow_report as report  # noqa: E402


def row(tx, maker, side="buy", opn=1):
    return {"transaction_hash": tx, "maker": maker, "side": side, "is_open_or_close": opn, "price_usd": 2e-6,
            "amount_usd": 30, "timestamp": 1000, "base_address": "TOK", "base_token": {"symbol": "T", "total_supply": "1000000000"}}


def test_parse_keeps_only_first_buys_and_closes_of_followed_wallets():
    sig = {}
    rows = [row("a", "W1"), row("b", "W1", opn=0), row("c", "W1", side="sell"), row("a", "W1")]
    assert C.parse(rows, "smartmoney", sig, wallets={"W1"}) == 1
    assert set(sig) == {"a", "c"} and sig["a"]["mc"] == 2000 and sig["c"]["res"] == "sell" and not sig["a"]["ctl"]


def test_other_wallets_only_enter_as_sampled_control():
    sig = {}
    C.parse([row(f"t{i}", "OTHER") for i in range(200)] + [row("s", "OTHER", side="sell")], "kol", sig, wallets={"W1"})
    assert 5 <= len(sig) <= 40 and all(s["ctl"] and s["side"] == "buy" for s in sig.values())


def test_report_writes(tmp_path):
    s = {"tx": "a", "side": "buy", "w": "W1", "t": 1, "res": "ok", "slip": 1.05, "ctl": False,
         "path": [[1, 2.2, 1.0, 2.0], [2, 2.0, 1.9, 1.9]]}
    src = tmp_path / "s.jsonl"
    src.write_text(json.dumps(s) + "\n" + json.dumps(dict(s, tx="b", t=2)))
    report.write(str(src), str(tmp_path / "S.md"))
    assert "with price path: **2**" in (tmp_path / "S.md").read_text()

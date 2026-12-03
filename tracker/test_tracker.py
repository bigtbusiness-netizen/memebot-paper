import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import report  # noqa: E402
import tracker  # noqa: E402

T0 = 1_700_000_000


def k(minute, o, h, l, c):
    return {"time": (T0 + minute * 60) * 1000, "open": o, "high": h, "low": l, "close": c}


def test_2x_first():
    o = tracker.outcome([k(0, 1, 1, 1, 1), k(1, 1, 1.5, 0.9, 1.4), k(2, 1.4, 2.1, 1.3, 2.0), k(3, 2, 2, 0.5, 0.6)], T0 + 30)
    assert o["res"] == "2x" and o["max_x"] == 2.1 and o["min_x"] == 0.5


def test_stop_first_ignores_later_pump():
    o = tracker.outcome([k(0, 1, 1, 1, 1), k(1, 1, 1.1, 0.6, 0.7), k(2, 0.7, 3, 0.7, 3)], T0 + 30)
    assert o["res"] == "stop"


def test_candles_before_first_sight_do_not_count():
    """The old study's flaw: a high from BEFORE the bot could see the coin must not count."""
    o = tracker.outcome([k(-2, 1, 5, 1, 1), k(0, 1, 1, 1, 1), k(1, 1, 1.2, 0.9, 1.1)], T0 + 30)
    assert o["res"] == "neither" and o["max_x"] == 1.2


def test_after_horizon_ignored():
    o = tracker.outcome([k(0, 1, 1, 1, 1), k(50, 1, 4, 1, 4)], T0 + 30)
    assert o["res"] == "nodata"


def test_report_writes(tmp_path):
    rows = [
        {"mint": "a", "t": T0, "mc": 4000, "res": "2x", "end_x": 1.5,
         "row": {"creator_token_status": "creator_hold", "creator_balance_rate": 0.05, "smart_degen_count": 2}},
        {"mint": "b", "t": T0, "mc": 6000, "res": "stop", "end_x": 0.3,
         "row": {"creator_token_status": "creator_close", "smart_degen_count": 0}},
        {"mint": "c", "t": T0, "mc": 3500, "res": None, "row": {}},
    ]
    src = tmp_path / "coins.jsonl"
    src.write_text("\n".join(json.dumps(r) for r in rows))
    dst = tmp_path / "SUMMARY.md"
    report.write(str(src), str(dst))
    s = dst.read_text()
    assert "scored: **2**" in s and "| BOT-LIKE: <$5k + dev holding + smart>=1 | 1 | **1 (100%)**" in s


def test_429_inside_good_reply_is_not_a_rate_limit():
    j = tracker._parse(0, '{"list":[{"time":1,"open":"0.00004291","close":"0.0000429"}]}', "")
    assert j["list"][0]["open"] == "0.00004291"


def test_real_rate_limit_raises():
    import pytest
    with pytest.raises(tracker.RateLimited):
        tracker._parse(1, "", "error 429 RATE_LIMIT_BANNED")


def test_path_is_relative_to_first_sight_and_capped():
    p = tracker.path([k(-1, 1, 9, 1, 2), k(0, 2, 2, 2, 2), k(1, 2, 3, 1, 2.5), k(200, 2, 50, 2, 2)], T0 + 30)
    assert p == [[0.5, 1.5, 0.5, 1.25]]


def test_exit_sim_basic():
    import exits
    path = [[1, 1.1, 0.95, 1.0], [2, 2.2, 1.0, 2.0], [3, 2.0, 0.5, 0.6]]
    full = exits.sim(path, 1.0, 1.0, 0.0, 0.35, 45, 0)        # sell all at 2x
    assert abs(full - (2 * 0.96 / 1.04 - 1 - (0.07 * 2 + 0.14) / 2)) < 1e-9
    stopped = exits.sim([[1, 1.0, 0.6, 0.7]], 1.0, 1.0, 0.0, 0.35, 45, 0)
    assert abs(stopped - (0.65 * 0.96 / 1.04 - 1 - 0.14)) < 1e-9
    timed = exits.sim([[1, 1.1, 0.9, 1.05], [10, 1.2, 1.0, 1.1]], 1.0, 1.0, 0.0, 0.35, 5, 0)
    assert abs(timed - (1.05 * 0.96 / 1.04 - 1 - 0.14)) < 1e-9

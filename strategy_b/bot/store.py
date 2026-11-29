"""SQLite persistence: positions, decision log, and balances."""
from __future__ import annotations

import json
import sqlite3
import threading
import time
from pathlib import Path

SCHEMA = """
CREATE TABLE IF NOT EXISTS positions (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  mint TEXT, symbol TEXT, mode TEXT,
  opened_at REAL, closed_at REAL,
  entry_price_usd REAL, peak_price_usd REAL, last_price_usd REAL,
  sol_in REAL, sol_out REAL DEFAULT 0,
  tokens REAL, tokens_left REAL,
  tp_hits INTEGER DEFAULT 0,
  status TEXT DEFAULT 'open',
  exit_reason TEXT,
  signal_score INTEGER, signal TEXT,
  entry_sig TEXT
);
CREATE TABLE IF NOT EXISTS events (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  ts REAL, kind TEXT, mint TEXT, symbol TEXT, msg TEXT, data TEXT
);
CREATE INDEX IF NOT EXISTS ix_pos_mint ON positions(mint);
"""


class Store:
    def __init__(self, path: str):
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(path, check_same_thread=False)
        self.db.row_factory = sqlite3.Row
        self.lock = threading.Lock()
        with self.lock:
            self.db.executescript(SCHEMA)

    # ---------- writes ----------
    def event(self, kind: str, msg: str, mint: str = "", symbol: str = "", data: dict | None = None):
        line = f"[{time.strftime('%H:%M:%S')}] {kind:<7} {symbol:<10} {msg}"
        print(line)
        with self.lock:
            self.db.execute(
                "INSERT INTO events(ts,kind,mint,symbol,msg,data) VALUES(?,?,?,?,?,?)",
                (time.time(), kind, mint, symbol, msg, json.dumps(data or {})),
            )
            self.db.commit()

    def open_position(self, **kw) -> int:
        kw.setdefault("opened_at", time.time())
        kw["tokens_left"] = kw["tokens"]
        kw["peak_price_usd"] = kw["last_price_usd"] = kw["entry_price_usd"]
        cols = ",".join(kw)
        with self.lock:
            cur = self.db.execute(
                f"INSERT INTO positions({cols}) VALUES({','.join('?' * len(kw))})", tuple(kw.values())
            )
            self.db.commit()
            return cur.lastrowid

    def update_position(self, pid: int, **kw):
        sets = ",".join(f"{k}=?" for k in kw)
        with self.lock:
            self.db.execute(f"UPDATE positions SET {sets} WHERE id=?", (*kw.values(), pid))
            self.db.commit()

    # ---------- reads ----------
    def open_positions(self) -> list[sqlite3.Row]:
        with self.lock:
            return self.db.execute("SELECT * FROM positions WHERE status='open'").fetchall()

    def ever_traded(self, mint: str) -> bool:
        with self.lock:
            return self.db.execute("SELECT 1 FROM positions WHERE mint=? LIMIT 1", (mint,)).fetchone() is not None

    def traded_symbol_since(self, symbol: str, since_ts: float) -> bool:
        with self.lock:
            return self.db.execute(
                "SELECT 1 FROM positions WHERE lower(symbol)=lower(?) AND opened_at>=? LIMIT 1", (symbol, since_ts)
            ).fetchone() is not None

    def version_start(self, version: str) -> float | None:
        with self.lock:
            r = self.db.execute("SELECT MIN(ts) FROM events WHERE kind='MARKER' AND symbol=?", (version,)).fetchone()
        return r[0] if r and r[0] else None

    def realized_today(self) -> float:
        start = time.mktime(time.localtime()[:3] + (0, 0, 0, 0, 0, -1))
        with self.lock:
            r = self.db.execute(
                "SELECT COALESCE(SUM(sol_out - sol_in),0) FROM positions WHERE status='closed' AND closed_at>=?",
                (start,),
            ).fetchone()
        return float(r[0])

    def paper_balance(self, start_sol: float) -> float:
        with self.lock:
            r = self.db.execute(
                "SELECT COALESCE(SUM(sol_out - sol_in),0) FROM positions WHERE mode='paper'"
            ).fetchone()
        return start_sol + float(r[0])

    def snapshot(self) -> dict:
        with self.lock:
            pos = [dict(r) for r in self.db.execute("SELECT * FROM positions ORDER BY id DESC LIMIT 100")]
            ev = [dict(r) for r in self.db.execute("SELECT ts,kind,symbol,msg FROM events ORDER BY id DESC LIMIT 150")]
        closed = [p for p in pos if p["status"] == "closed"]
        wins = [p for p in closed if p["sol_out"] > p["sol_in"]]
        return {
            "positions": pos,
            "events": ev,
            "stats": {
                "closed": len(closed),
                "win_rate": round(100 * len(wins) / len(closed), 1) if closed else None,
                "realized_sol": round(sum(p["sol_out"] - p["sol_in"] for p in closed), 4),
                "realized_today_sol": round(self.realized_today(), 4),
            },
        }

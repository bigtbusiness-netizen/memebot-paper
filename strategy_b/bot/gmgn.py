"""Thin wrapper around gmgn-cli (read-only market/token commands). Never prints the API key."""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import threading
import time

GM = os.environ.get("GMGN_CLI") or shutil.which("gmgn-cli") or "gmgn-cli"


class GmgnError(Exception):
    pass


RATE_COOLDOWN_S = 330  # GMGN bans for up to 5 min and EXTENDS the ban on every request during it


class Gmgn:
    """Strategy B shares its API key with the main paper bot, so it must stay a tiny fraction of the
    key's rate budget: >= 5 s between calls, and a hard stop of all calls while rate-limited."""

    def __init__(self, min_gap_s: float = float(os.environ.get("GMGN_MIN_GAP_S", 5)), timeout_s: float = 20,
                 retries: int = 2):
        self.min_gap = min_gap_s
        self.timeout = timeout_s
        self.retries = retries
        self._last = 0.0
        self._lock = threading.Lock()
        self.calls = 0
        self.errors = 0
        self.last_error = ""
        self.cooldown_until = 0.0
        self.rate_limited = 0

    def _redact(self, s: str) -> str:
        key = os.environ.get("GMGN_API_KEY", "")
        return s.replace(key, "<key>") if key else s

    def call(self, *args: str):
        if time.time() < self.cooldown_until:
            raise GmgnError(f"rate-limit cooldown, {self.cooldown_until - time.time():.0f}s left")
        last = ""
        for attempt in range(self.retries):
            with self._lock:
                wait = self._last + self.min_gap - time.time()
                if wait > 0:
                    time.sleep(wait)
                self._last = time.time()
            self.calls += 1
            try:
                p = subprocess.run([GM, *args, "--raw"], capture_output=True, text=True, timeout=self.timeout)
                out = p.stdout.strip()
                if p.returncode == 0 and out:
                    return json.loads(out)
                last = (p.stderr or out or f"exit {p.returncode}")[:200]
            except subprocess.TimeoutExpired:
                last = "timeout"
            except json.JSONDecodeError:
                last = f"non-JSON reply: {out[:120]}"
            self.errors += 1
            self.last_error = self._redact(last)
            if "429" in last or "RATE_LIMIT" in last:
                self.rate_limited += 1
                self.cooldown_until = time.time() + RATE_COOLDOWN_S
                raise GmgnError(self._redact(f"rate limited, pausing GMGN {RATE_COOLDOWN_S}s: {last[:120]}"))
            time.sleep(3 * (attempt + 1))
        raise GmgnError(self._redact(f"gmgn-cli {' '.join(args[:2])} failed: {last}"))

    # ---- typed helpers ----
    def trending(self, interval: str, limit: int = 100, **filters) -> list[dict]:
        args = ["market", "trending", "--chain", "sol", "--interval", interval, "--limit", str(limit)]
        for k, v in filters.items():
            args += [f"--{k.replace('_', '-')}", str(v)]
        d = self.call(*args)
        data = d.get("data", d) if isinstance(d, dict) else d
        rows = data.get("rank", data) if isinstance(data, dict) else data
        return rows if isinstance(rows, list) else []

    def token_info(self, mint: str) -> dict:
        d = self.call("token", "info", "--chain", "sol", "--address", mint)
        if not isinstance(d, dict):
            raise GmgnError("token info: unexpected shape")
        return d

    def token_security(self, mint: str) -> dict:
        d = self.call("token", "security", "--chain", "sol", "--address", mint)
        if not isinstance(d, dict):
            raise GmgnError("token security: unexpected shape")
        return d

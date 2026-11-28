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


class Gmgn:
    def __init__(self, min_gap_s: float = 1.2, timeout_s: float = 20, retries: int = 3):
        self.min_gap = min_gap_s
        self.timeout = timeout_s
        self.retries = retries
        self._last = 0.0
        self._lock = threading.Lock()
        self.calls = 0
        self.errors = 0
        self.last_error = ""

    def _redact(self, s: str) -> str:
        key = os.environ.get("GMGN_API_KEY", "")
        return s.replace(key, "<key>") if key else s

    def call(self, *args: str):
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
            time.sleep(2 * (attempt + 1) + (5 if "429" in last or "rate" in last.lower() else 0))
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

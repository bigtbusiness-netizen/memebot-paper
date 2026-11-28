"""Order execution. PaperExecutor simulates fills on live prices; LiveExecutor swaps via Jupiter.

Both return Fill objects so the strategy never knows which one it's talking to.
"""
from __future__ import annotations

import base64
import time
from dataclasses import dataclass
from typing import Optional

import httpx

from .config import CFG
from .scanner import Market

SOL_MINT = "So11111111111111111111111111111111111111112"
JUP = "https://lite-api.jup.ag/swap/v1"
LAMPORTS = 1_000_000_000


@dataclass
class Fill:
    ok: bool
    tokens: float = 0.0       # tokens received (buy) or sold (sell), raw units for live
    sol: float = 0.0          # SOL spent (buy) or received (sell)
    price_usd: float = 0.0
    sig: str = ""
    error: str = ""


def sol_usd(client: httpx.Client) -> float:
    """SOL price from DexScreener's deepest SOL/USD pair."""
    r = client.get(f"https://api.dexscreener.com/latest/dex/tokens/{SOL_MINT}", timeout=10)
    r.raise_for_status()
    pairs = [
        p for p in r.json().get("pairs") or []
        if p.get("chainId") == "solana" and p["baseToken"]["address"] == SOL_MINT
        and p["quoteToken"]["symbol"] in ("USDC", "USDT")
    ]
    best = max(pairs, key=lambda p: (p.get("liquidity") or {}).get("usd") or 0)
    return float(best["priceUsd"])


class PaperExecutor:
    """Fills at the live price, minus half the max slippage + 1.5% fees each way (3% total per side),
    plus a fixed network fee per tx and token-account rent on every buy (assumed not refunded)."""

    mode = "paper"
    COST = 0.015

    def __init__(self, client: httpx.Client):
        self.c = client

    def _haircut(self) -> float:
        return CFG.slippage_bps / 10_000 / 2 + self.COST  # assume half of max slippage on avg

    def buy(self, m: Market, sol: float) -> Fill:
        su = sol_usd(self.c)
        spend = max(0.0, sol - CFG.fee_per_tx_sol - CFG.account_rent_sol)
        tokens = spend * su * (1 - self._haircut()) / m.price_usd
        return Fill(True, tokens=tokens, sol=sol, price_usd=m.price_usd, sig="paper")

    def sell(self, mint: str, tokens: float, price_usd: float) -> Fill:
        su = sol_usd(self.c)
        sol = max(0.0, tokens * price_usd * (1 - self._haircut()) / su - CFG.fee_per_tx_sol)
        return Fill(True, tokens=tokens, sol=sol, price_usd=price_usd, sig="paper")


class LiveExecutor:
    """Real swaps: Jupiter quote -> swap tx -> sign locally -> send via your RPC."""

    mode = "live"

    def __init__(self, client: httpx.Client):
        try:
            from solders.keypair import Keypair  # type: ignore
        except ImportError as e:
            raise SystemExit("Live mode needs: .venv/bin/pip install solders base58") from e
        if not CFG.wallet_private_key:
            raise SystemExit("LIVE_TRADING=true but WALLET_PRIVATE_KEY is empty in .env")
        self.c = client
        self.kp = Keypair.from_base58_string(CFG.wallet_private_key.strip())
        self.pub = str(self.kp.pubkey())

    # ---- public ----
    def buy(self, m: Market, sol: float) -> Fill:
        bal = self._sol_balance()
        if bal < sol + 0.01:
            return Fill(False, error=f"wallet {bal:.3f} SOL < {sol + 0.01:.3f} needed")
        lamports = int(sol * LAMPORTS)
        return self._swap(SOL_MINT, m.mint, lamports, buying=True, price_usd=m.price_usd)

    def sell(self, mint: str, tokens: float, price_usd: float) -> Fill:
        held = self._token_balance(mint)
        amount = int(min(tokens, held))
        if amount <= 0:
            return Fill(False, error="no token balance")
        return self._swap(mint, SOL_MINT, amount, buying=False, price_usd=price_usd)

    # ---- internals ----
    def _swap(self, inp: str, out: str, amount: int, buying: bool, price_usd: float) -> Fill:
        from solders.transaction import VersionedTransaction  # type: ignore

        try:
            q = self.c.get(
                f"{JUP}/quote",
                params={"inputMint": inp, "outputMint": out, "amount": amount, "slippageBps": CFG.slippage_bps},
                timeout=15,
            )
            q.raise_for_status()
            quote = q.json()
            s = self.c.post(
                f"{JUP}/swap",
                json={
                    "quoteResponse": quote,
                    "userPublicKey": self.pub,
                    "wrapAndUnwrapSol": True,
                    "dynamicComputeUnitLimit": True,
                    "prioritizationFeeLamports": CFG.priority_fee_lamports,
                },
                timeout=20,
            )
            s.raise_for_status()
            raw = base64.b64decode(s.json()["swapTransaction"])
            tx = VersionedTransaction.from_bytes(raw)
            signed = VersionedTransaction(tx.message, [self.kp])
            sig = self._rpc(
                "sendTransaction",
                [base64.b64encode(bytes(signed)).decode(), {"encoding": "base64", "skipPreflight": True, "maxRetries": 3}],
            )
            if not self._confirm(sig):
                return Fill(False, sig=sig, error="not confirmed in 60s")
        except Exception as e:  # noqa: BLE001
            return Fill(False, error=f"{e.__class__.__name__}: {e}")

        out_amt = int(quote["outAmount"])
        if buying:
            return Fill(True, tokens=out_amt, sol=amount / LAMPORTS, price_usd=price_usd, sig=sig)
        return Fill(True, tokens=amount, sol=out_amt / LAMPORTS, price_usd=price_usd, sig=sig)

    def _rpc(self, method: str, params: list):
        r = self.c.post(CFG.rpc_url, json={"jsonrpc": "2.0", "id": 1, "method": method, "params": params}, timeout=20)
        r.raise_for_status()
        d = r.json()
        if "error" in d:
            raise RuntimeError(d["error"])
        return d["result"]

    def _confirm(self, sig: str, timeout: float = 60) -> bool:
        end = time.time() + timeout
        while time.time() < end:
            st = self._rpc("getSignatureStatuses", [[sig]])["value"][0]
            if st:
                if st.get("err"):
                    raise RuntimeError(f"tx failed: {st['err']}")
                if st.get("confirmationStatus") in ("confirmed", "finalized"):
                    return True
            time.sleep(2)
        return False

    def _sol_balance(self) -> float:
        return self._rpc("getBalance", [self.pub])["value"] / LAMPORTS

    def _token_balance(self, mint: str) -> float:
        res = self._rpc("getTokenAccountsByOwner", [self.pub, {"mint": mint}, {"encoding": "jsonParsed"}])
        return sum(int(a["account"]["data"]["parsed"]["info"]["tokenAmount"]["amount"]) for a in res["value"])


def make_executor(client: httpx.Client):
    return LiveExecutor(client) if CFG.live_trading else PaperExecutor(client)

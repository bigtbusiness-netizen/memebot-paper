"""All tunables live here and are overridable from .env."""
from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")


def _f(name: str, default: float) -> float:
    return float(os.getenv(name, default))


def _i(name: str, default: int) -> int:
    return int(os.getenv(name, default))


def _b(name: str, default: bool) -> bool:
    return os.getenv(name, str(default)).strip().lower() in ("1", "true", "yes", "on")


@dataclass
class Config:
    # --- mode ---
    live_trading: bool = field(default_factory=lambda: _b("LIVE_TRADING", False))
    paper_start_sol: float = field(default_factory=lambda: _f("PAPER_START_SOL", 5.0))
    loop_seconds: int = field(default_factory=lambda: _i("LOOP_SECONDS", 20))

    # --- own signal engine (bot/signals.py) ---
    signal_min_score: int = field(default_factory=lambda: _i("SIGNAL_MIN_SCORE", 60))
    signal_confirm_scans: int = field(default_factory=lambda: _i("SIGNAL_CONFIRM_SCANS", 2))
    watch_minutes: float = field(default_factory=lambda: _f("WATCH_MINUTES", 60))
    max_watch: int = field(default_factory=lambda: _i("MAX_WATCH", 120))

    # --- universe filters ---
    min_liquidity_usd: float = field(default_factory=lambda: _f("MIN_LIQUIDITY_USD", 15000))
    allow_bonding_curve: bool = field(default_factory=lambda: _b("ALLOW_BONDING_CURVE", False))
    min_fdv_usd: float = field(default_factory=lambda: _f("MIN_FDV_USD", 30000))
    max_fdv_usd: float = field(default_factory=lambda: _f("MAX_FDV_USD", 5_000_000))
    min_age_minutes: float = field(default_factory=lambda: _f("MIN_AGE_MINUTES", 5))
    max_age_hours: float = field(default_factory=lambda: _f("MAX_AGE_HOURS", 24))
    min_vol_m5_usd: float = field(default_factory=lambda: _f("MIN_VOL_M5_USD", 3000))
    min_buy_sell_ratio_m5: float = field(default_factory=lambda: _f("MIN_BUY_SELL_RATIO_M5", 1.2))

    # --- safety (GMGN fields) ---
    max_rug_ratio: float = field(default_factory=lambda: _f("MAX_RUG_RATIO", 0.3))
    max_bundler_rate: float = field(default_factory=lambda: _f("MAX_BUNDLER_RATE", 0.3))
    max_top10: float = field(default_factory=lambda: _f("MAX_TOP10", 0.35))
    max_entrapment: float = field(default_factory=lambda: _f("MAX_ENTRAPMENT", 0.3))
    max_bot_rate: float = field(default_factory=lambda: _f("MAX_BOT_RATE", 0.7))
    max_dev_hold: float = field(default_factory=lambda: _f("MAX_DEV_HOLD", 0.1))
    max_twitter_dup: int = field(default_factory=lambda: _i("MAX_TWITTER_DUP", 2))        # same as main bot
    symbol_cooldown_hours: float = field(default_factory=lambda: _f("SYMBOL_COOLDOWN_HOURS", 24))
    exit_check_seconds: int = field(default_factory=lambda: _i("EXIT_CHECK_SECONDS", 15))
    liq_pull_pct: float = field(default_factory=lambda: _f("LIQ_PULL_PCT", 30))  # exit if liquidity falls this much from its high
    strategy_version: str = field(default_factory=lambda: os.getenv("STRATEGY_VERSION", "v2"))

    # --- paper costs (on top of half the max slippage each way) ---
    fee_per_tx_sol: float = field(default_factory=lambda: _f("FEE_PER_TX_SOL", 0.001))
    account_rent_sol: float = field(default_factory=lambda: _f("ACCOUNT_RENT_SOL", 0.00204))

    # --- run control (GitHub Actions) ---
    run_minutes: float = field(default_factory=lambda: _f("RUN_MINUTES", 0))  # 0 = forever
    state_dir: str = field(default_factory=lambda: os.getenv("STATE_DIR", ""))  # where SUMMARY.md / trades.csv go

    # --- sizing / risk ---
    position_size_sol: float = field(default_factory=lambda: _f("POSITION_SIZE_SOL", 0.1))
    max_open_positions: int = field(default_factory=lambda: _i("MAX_OPEN_POSITIONS", 3))
    max_daily_loss_sol: float = field(default_factory=lambda: _f("MAX_DAILY_LOSS_SOL", 0.5))
    slippage_bps: int = field(default_factory=lambda: _i("SLIPPAGE_BPS", 300))

    # --- exits ---
    stop_loss_pct: float = field(default_factory=lambda: _f("STOP_LOSS_PCT", 25))
    # "gain%:fraction_to_sell" pairs, e.g. 50:0.5 = at +50% sell half of what's left
    tp_ladder: str = field(default_factory=lambda: os.getenv("TP_LADDER", "50:0.5,100:0.5,300:1.0"))
    trailing_stop_pct: float = field(default_factory=lambda: _f("TRAILING_STOP_PCT", 30))
    time_stop_minutes: float = field(default_factory=lambda: _f("TIME_STOP_MINUTES", 90))

    # --- live execution ---
    rpc_url: str = field(default_factory=lambda: os.getenv("SOLANA_RPC_URL", "https://api.mainnet-beta.solana.com"))
    wallet_private_key: str = field(default_factory=lambda: os.getenv("WALLET_PRIVATE_KEY", ""))
    priority_fee_lamports: int = field(default_factory=lambda: _i("PRIORITY_FEE_LAMPORTS", 200_000))

    # --- dashboard ---
    dashboard_port: int = field(default_factory=lambda: _i("DASHBOARD_PORT", 8000))
    db_path: str = field(default_factory=lambda: os.getenv("DB_PATH", str(ROOT / "data" / "bot.db")))

    def ladder(self) -> list[tuple[float, float]]:
        out = []
        for part in self.tp_ladder.split(","):
            gain, frac = part.split(":")
            out.append((float(gain), float(frac)))
        return sorted(out)


CFG = Config()

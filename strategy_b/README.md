# Strategy B — GMGN paper bot (older, deeper coins)

**Paper only. No wallet, no private key, nothing is ever really bought or sold.**

A second strategy running next to the main paper bot so the two can be compared.

| | Main bot (`demo.py`) | Strategy B (`strategy_b/`) |
|---|---|---|
| Coins | brand-new pump.fun, $3k–5k mcap | 5 min–24 h old, $30k–5M mcap, ≥ $15k liquidity |
| Data | GMGN trenches | GMGN trending 5m + 1h |
| Entry | filters + survival re-checks | GMGN safety fields + order-flow score ≥ 60 on 2 scans in a row + `token security` |
| Exits | TP1 +100% half, 30% trail, −35% stop | −25% stop, TP +50/+100/+300%, 30% trail after TP1, 90 min time stop |
| Stake | $2 | 0.1 SOL |
| Costs | 4%/side + fee + rent | 3%/side + 0.001 SOL/tx + 0.00204 SOL rent per buy |

GMGN key: B runs on GMGN's public read-only demo key so it never eats into the main bot's
rate budget (the main bot uses nearly all of the `GMGN_API_KEY` secret's limit). Add a repo secret
`GMGN_API_KEY_B` to give B its own key.

Results: `SUMMARY.md` and `trades.csv` on the **`state-b`** branch, updated every 30 min.

Score (`bot/signals.py`, 0–100): buy pressure 25, volume acceleration 25, momentum 20, liquidity depth 15,
activity 15, smart money/KOL 10; minus chasing (−15), late (−15), dumping (−20).

Stop: `gh workflow disable strategy-b.yml -R bigtbusiness-netizen/memebot-paper`
Local: `cd strategy_b && GMGN_API_KEY=... python -m bot.main` (dashboard on http://localhost:8000).

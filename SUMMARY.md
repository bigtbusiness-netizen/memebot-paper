# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-10 03:55 EET
- signals (a followed wallet opens a new coin): **268** | with price path: **247** of 300 needed | waiting ~95 min: 16 | no data: 5
- our entry = close of the minute they bought. Median price we pay vs theirs: **+3.2%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-10.0%** | -5.1% | -14.7% | 22% | -12.9% (n=3147) |
| +40% sell all, stop -20%, 20m | **-8.2%** | -3.7% | -12.6% | 29% | -10.3% (n=3147) |
| +100% half, trail 30%, stop -10%, 90m | **-3.6%** | +2.8% | -10.0% | 15% | -7.6% (n=3147) |
| hold 90m, stop -50% (no target) | **-20.4%** | -15.6% | -25.2% | 9% | -19.4% (n=3147) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 24 | -24.7% | 8% |
| 4fZFcK.. | 28 | +7.6% | 32% |
| 78N177.. | 63 | -24.7% | 5% |
| 7B9kAf.. | 5 | -20.2% | 20% |
| 7fcKWS.. | 25 | -11.5% | 24% |
| ALk1gE.. | 5 | -9.4% | 20% |
| AsrqY9.. | 25 | -11.5% | 24% |
| FESMnW.. | 42 | +13.9% | 48% |
| HEBov9.. | 5 | -20.2% | 20% |
| mbCE1K.. | 25 | -11.5% | 24% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-10 10:36 EET
- signals (a followed wallet opens a new coin): **284** | with price path: **275** of 300 needed | waiting ~95 min: 4 | no data: 5
- our entry = close of the minute they bought. Median price we pay vs theirs: **+2.7%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-9.6%** | -5.3% | -13.8% | 22% | -12.7% (n=3911) |
| +40% sell all, stop -20%, 20m | **-8.1%** | -3.3% | -12.8% | 29% | -10.0% (n=3911) |
| +100% half, trail 30%, stop -10%, 90m | **-3.7%** | +3.2% | -10.6% | 15% | -7.5% (n=3911) |
| hold 90m, stop -50% (no target) | **-18.7%** | -9.4% | -27.9% | 10% | -18.3% (n=3911) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 26 | -24.9% | 8% |
| 4fZFcK.. | 36 | +0.2% | 28% |
| 78N177.. | 67 | -24.6% | 4% |
| 7B9kAf.. | 5 | -20.2% | 20% |
| 7fcKWS.. | 26 | -11.4% | 23% |
| ALk1gE.. | 5 | -9.4% | 20% |
| AsrqY9.. | 26 | -11.4% | 23% |
| FESMnW.. | 53 | +15.1% | 47% |
| HEBov9.. | 5 | -20.2% | 20% |
| mbCE1K.. | 26 | -11.4% | 23% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-10 10:06 EET
- signals (a followed wallet opens a new coin): **282** | with price path: **273** of 300 needed | waiting ~95 min: 4 | no data: 5
- our entry = close of the minute they bought. Median price we pay vs theirs: **+2.7%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-9.8%** | -5.3% | -14.3% | 22% | -12.8% (n=3873) |
| +40% sell all, stop -20%, 20m | **-8.1%** | -3.3% | -12.8% | 29% | -10.1% (n=3873) |
| +100% half, trail 30%, stop -10%, 90m | **-3.6%** | +3.3% | -10.5% | 15% | -7.5% (n=3873) |
| hold 90m, stop -50% (no target) | **-19.6%** | -9.4% | -29.7% | 10% | -18.4% (n=3873) |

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
| FESMnW.. | 51 | +14.8% | 47% |
| HEBov9.. | 5 | -20.2% | 20% |
| mbCE1K.. | 26 | -11.4% | 23% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

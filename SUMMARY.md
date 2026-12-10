# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-10 06:25 EET
- signals (a followed wallet opens a new coin): **275** | with price path: **264** of 300 needed | waiting ~95 min: 6 | no data: 5
- our entry = close of the minute they bought. Median price we pay vs theirs: **+3.2%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-10.3%** | -4.4% | -16.2% | 22% | -13.0% (n=3478) |
| +40% sell all, stop -20%, 20m | **-8.5%** | -2.7% | -14.2% | 28% | -10.2% (n=3478) |
| +100% half, trail 30%, stop -10%, 90m | **-3.9%** | +3.9% | -11.6% | 15% | -7.6% (n=3478) |
| hold 90m, stop -50% (no target) | **-20.8%** | -8.4% | -33.1% | 9% | -18.6% (n=3478) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 25 | -24.3% | 8% |
| 4fZFcK.. | 36 | +0.2% | 28% |
| 78N177.. | 67 | -24.6% | 4% |
| 7B9kAf.. | 5 | -20.2% | 20% |
| 7fcKWS.. | 26 | -11.4% | 23% |
| ALk1gE.. | 5 | -9.4% | 20% |
| AsrqY9.. | 26 | -11.4% | 23% |
| FESMnW.. | 43 | +15.6% | 49% |
| HEBov9.. | 5 | -20.2% | 20% |
| mbCE1K.. | 26 | -11.4% | 23% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-09 06:13 EET
- signals (a followed wallet opens a new coin): **72** | with price path: **62** of 300 needed | waiting ~95 min: 10 | no data: 0
- our entry = close of the minute they bought. Median price we pay vs theirs: **+5.1%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-9.6%** | -20.8% | +1.6% | 23% | -13.5% (n=1122) |
| +40% sell all, stop -20%, 20m | **-8.2%** | -10.6% | -5.7% | 31% | -10.0% (n=1122) |
| +100% half, trail 30%, stop -10%, 90m | **+1.2%** | -14.1% | +16.5% | 18% | -7.7% (n=1122) |
| hold 90m, stop -50% (no target) | **-23.0%** | -41.2% | -4.8% | 8% | -20.5% (n=1122) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 12 | -35.3% | 0% |
| 4fZFcK.. | 6 | +11.6% | 33% |
| 78N177.. | 7 | -29.4% | 0% |
| 7B9kAf.. | 1 | -40.6% | 0% |
| 7fcKWS.. | 7 | -2.9% | 29% |
| ALk1gE.. | 3 | -8.3% | 33% |
| AsrqY9.. | 7 | -2.9% | 29% |
| FESMnW.. | 11 | +12.1% | 45% |
| HEBov9.. | 1 | -40.6% | 0% |
| mbCE1K.. | 7 | -2.9% | 29% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

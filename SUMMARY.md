# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-09 08:23 EET
- signals (a followed wallet opens a new coin): **77** | with price path: **74** of 300 needed | waiting ~95 min: 3 | no data: 0
- our entry = close of the minute they bought. Median price we pay vs theirs: **+3.0%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-8.0%** | -6.4% | -9.7% | 23% | -14.0% (n=1300) |
| +40% sell all, stop -20%, 20m | **-7.2%** | -5.6% | -8.7% | 31% | -10.5% (n=1300) |
| +100% half, trail 30%, stop -10%, 90m | **+1.5%** | +0.4% | +2.7% | 19% | -8.4% (n=1300) |
| hold 90m, stop -50% (no target) | **-16.1%** | -16.3% | -16.0% | 9% | -19.8% (n=1300) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 17 | -26.0% | 6% |
| 4fZFcK.. | 10 | +9.4% | 30% |
| 78N177.. | 7 | -29.4% | 0% |
| 7B9kAf.. | 1 | -40.6% | 0% |
| 7fcKWS.. | 7 | -2.9% | 29% |
| ALk1gE.. | 3 | -8.3% | 33% |
| AsrqY9.. | 7 | -2.9% | 29% |
| FESMnW.. | 14 | +8.9% | 43% |
| HEBov9.. | 1 | -40.6% | 0% |
| mbCE1K.. | 7 | -2.9% | 29% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

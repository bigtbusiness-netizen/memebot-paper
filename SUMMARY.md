# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-09 05:13 EET
- signals (a followed wallet opens a new coin): **67** | with price path: **60** of 300 needed | waiting ~95 min: 7 | no data: 0
- our entry = close of the minute they bought. Median price we pay vs theirs: **+6.0%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-8.6%** | -20.1% | +3.0% | 23% | -13.5% (n=1001) |
| +40% sell all, stop -20%, 20m | **-8.5%** | -10.1% | -6.8% | 30% | -10.1% (n=1001) |
| +100% half, trail 30%, stop -10%, 90m | **+1.8%** | -14.0% | +17.6% | 18% | -7.8% (n=1001) |
| hold 90m, stop -50% (no target) | **-21.9%** | -40.8% | -3.1% | 8% | -19.9% (n=1001) |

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
| FESMnW.. | 9 | +23.8% | 56% |
| HEBov9.. | 1 | -40.6% | 0% |
| mbCE1K.. | 7 | -2.9% | 29% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

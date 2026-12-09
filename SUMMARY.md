# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-09 05:43 EET
- signals (a followed wallet opens a new coin): **69** | with price path: **61** of 300 needed | waiting ~95 min: 8 | no data: 0
- our entry = close of the minute they bought. Median price we pay vs theirs: **+4.1%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-9.1%** | -20.1% | +1.6% | 23% | -13.2% (n=1069) |
| +40% sell all, stop -20%, 20m | **-8.8%** | -10.1% | -7.4% | 30% | -9.7% (n=1069) |
| +100% half, trail 30%, stop -10%, 90m | **+1.5%** | -14.0% | +16.5% | 18% | -7.5% (n=1069) |
| hold 90m, stop -50% (no target) | **-22.5%** | -40.8% | -4.8% | 8% | -20.0% (n=1069) |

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
| FESMnW.. | 10 | +17.3% | 50% |
| HEBov9.. | 1 | -40.6% | 0% |
| mbCE1K.. | 7 | -2.9% | 29% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

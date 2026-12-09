# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-09 06:43 EET
- signals (a followed wallet opens a new coin): **73** | with price path: **67** of 300 needed | waiting ~95 min: 6 | no data: 0
- our entry = close of the minute they bought. Median price we pay vs theirs: **+4.1%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-7.8%** | -14.9% | -0.9% | 24% | -13.2% (n=1166) |
| +40% sell all, stop -20%, 20m | **-6.8%** | -8.3% | -5.4% | 33% | -10.1% (n=1166) |
| +100% half, trail 30%, stop -10%, 90m | **+2.1%** | -8.1% | +12.1% | 19% | -7.8% (n=1166) |
| hold 90m, stop -50% (no target) | **-19.3%** | -22.4% | -16.3% | 9% | -20.4% (n=1166) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 16 | -26.5% | 6% |
| 4fZFcK.. | 6 | +11.6% | 33% |
| 78N177.. | 7 | -29.4% | 0% |
| 7B9kAf.. | 1 | -40.6% | 0% |
| 7fcKWS.. | 7 | -2.9% | 29% |
| ALk1gE.. | 3 | -8.3% | 33% |
| AsrqY9.. | 7 | -2.9% | 29% |
| FESMnW.. | 12 | +17.2% | 50% |
| HEBov9.. | 1 | -40.6% | 0% |
| mbCE1K.. | 7 | -2.9% | 29% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

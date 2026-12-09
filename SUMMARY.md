# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-09 07:13 EET
- signals (a followed wallet opens a new coin): **75** | with price path: **69** of 300 needed | waiting ~95 min: 6 | no data: 0
- our entry = close of the minute they bought. Median price we pay vs theirs: **+4.0%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-8.4%** | -11.4% | -5.4% | 23% | -13.5% (n=1200) |
| +40% sell all, stop -20%, 20m | **-7.3%** | -7.2% | -7.4% | 32% | -10.1% (n=1200) |
| +100% half, trail 30%, stop -10%, 90m | **+1.6%** | -4.2% | +7.1% | 19% | -7.9% (n=1200) |
| hold 90m, stop -50% (no target) | **-19.8%** | -13.9% | -25.6% | 9% | -20.7% (n=1200) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 17 | -26.0% | 6% |
| 4fZFcK.. | 6 | +11.6% | 33% |
| 78N177.. | 7 | -29.4% | 0% |
| 7B9kAf.. | 1 | -40.6% | 0% |
| 7fcKWS.. | 7 | -2.9% | 29% |
| ALk1gE.. | 3 | -8.3% | 33% |
| AsrqY9.. | 7 | -2.9% | 29% |
| FESMnW.. | 13 | +12.7% | 46% |
| HEBov9.. | 1 | -40.6% | 0% |
| mbCE1K.. | 7 | -2.9% | 29% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

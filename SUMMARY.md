# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-09 10:23 EET
- signals (a followed wallet opens a new coin): **81** | with price path: **77** of 300 needed | waiting ~95 min: 4 | no data: 0
- our entry = close of the minute they bought. Median price we pay vs theirs: **+2.3%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-6.9%** | -7.3% | -6.5% | 23% | -12.8% (n=1469) |
| +40% sell all, stop -20%, 20m | **-5.8%** | -6.2% | -5.3% | 34% | -10.4% (n=1469) |
| +100% half, trail 30%, stop -10%, 90m | **+2.7%** | -0.1% | +5.4% | 19% | -7.2% (n=1469) |
| hold 90m, stop -50% (no target) | **-13.4%** | -17.3% | -9.7% | 10% | -20.0% (n=1469) |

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
| FESMnW.. | 17 | +11.0% | 41% |
| HEBov9.. | 1 | -40.6% | 0% |
| mbCE1K.. | 7 | -2.9% | 29% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

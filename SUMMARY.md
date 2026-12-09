# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-09 15:34 EET
- signals (a followed wallet opens a new coin): **115** | with price path: **93** of 300 needed | waiting ~95 min: 22 | no data: 0
- our entry = close of the minute they bought. Median price we pay vs theirs: **+2.3%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-0.1%** | -7.8% | +7.3% | 29% | -12.3% (n=1793) |
| +40% sell all, stop -20%, 20m | **-3.9%** | -8.1% | +0.2% | 38% | -10.2% (n=1793) |
| +100% half, trail 30%, stop -10%, 90m | **+6.9%** | +0.8% | +12.8% | 24% | -7.1% (n=1793) |
| hold 90m, stop -50% (no target) | **-6.4%** | -14.0% | +0.9% | 14% | -18.8% (n=1793) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 17 | -26.0% | 6% |
| 4fZFcK.. | 14 | +8.8% | 29% |
| 78N177.. | 7 | -29.4% | 0% |
| 7B9kAf.. | 1 | -40.6% | 0% |
| 7fcKWS.. | 7 | -2.9% | 29% |
| ALk1gE.. | 3 | -8.3% | 33% |
| AsrqY9.. | 7 | -2.9% | 29% |
| FESMnW.. | 29 | +23.4% | 52% |
| HEBov9.. | 1 | -40.6% | 0% |
| mbCE1K.. | 7 | -2.9% | 29% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

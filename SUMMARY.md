# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-09 11:23 EET
- signals (a followed wallet opens a new coin): **84** | with price path: **81** of 300 needed | waiting ~95 min: 3 | no data: 0
- our entry = close of the minute they bought. Median price we pay vs theirs: **+2.3%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-3.6%** | -4.0% | -3.2% | 26% | -12.4% (n=1563) |
| +40% sell all, stop -20%, 20m | **-4.7%** | -5.8% | -3.7% | 36% | -10.2% (n=1563) |
| +100% half, trail 30%, stop -10%, 90m | **+4.2%** | +3.4% | +4.9% | 21% | -7.5% (n=1563) |
| hold 90m, stop -50% (no target) | **-11.5%** | -10.7% | -12.2% | 11% | -20.0% (n=1563) |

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
| FESMnW.. | 21 | +20.4% | 48% |
| HEBov9.. | 1 | -40.6% | 0% |
| mbCE1K.. | 7 | -2.9% | 29% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-09 03:42 EET
- signals (a followed wallet opens a new coin): **60** | with price path: **47** of 300 needed | waiting ~95 min: 13 | no data: 0
- our entry = close of the minute they bought. Median price we pay vs theirs: **+4.1%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-8.5%** | -29.0% | +11.2% | 23% | -13.6% (n=759) |
| +40% sell all, stop -20%, 20m | **-8.5%** | -9.0% | -8.0% | 30% | -9.6% (n=759) |
| +100% half, trail 30%, stop -10%, 90m | **+0.5%** | -16.2% | +16.4% | 17% | -7.5% (n=759) |
| hold 90m, stop -50% (no target) | **-14.9%** | -40.6% | +9.8% | 11% | -20.2% (n=759) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 9 | -33.6% | 0% |
| 4fZFcK.. | 3 | +63.7% | 67% |
| 78N177.. | 7 | -29.4% | 0% |
| 7B9kAf.. | 1 | -40.6% | 0% |
| 7fcKWS.. | 5 | -13.2% | 20% |
| ALk1gE.. | 2 | -8.3% | 50% |
| AsrqY9.. | 5 | -13.2% | 20% |
| FESMnW.. | 9 | +23.8% | 56% |
| HEBov9.. | 1 | -40.6% | 0% |
| mbCE1K.. | 5 | -13.2% | 20% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

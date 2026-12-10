# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-10 04:25 EET
- signals (a followed wallet opens a new coin): **268** | with price path: **252** of 300 needed | waiting ~95 min: 11 | no data: 5
- our entry = close of the minute they bought. Median price we pay vs theirs: **+3.0%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-9.7%** | -5.0% | -14.5% | 22% | -12.9% (n=3209) |
| +40% sell all, stop -20%, 20m | **-8.1%** | -3.8% | -12.5% | 29% | -10.2% (n=3209) |
| +100% half, trail 30%, stop -10%, 90m | **-3.5%** | +3.1% | -10.2% | 15% | -7.6% (n=3209) |
| hold 90m, stop -50% (no target) | **-20.3%** | -13.9% | -26.6% | 9% | -19.2% (n=3209) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 24 | -24.7% | 8% |
| 4fZFcK.. | 29 | +5.9% | 31% |
| 78N177.. | 63 | -24.7% | 5% |
| 7B9kAf.. | 5 | -20.2% | 20% |
| 7fcKWS.. | 26 | -11.4% | 23% |
| ALk1gE.. | 5 | -9.4% | 20% |
| AsrqY9.. | 26 | -11.4% | 23% |
| FESMnW.. | 43 | +15.6% | 49% |
| HEBov9.. | 5 | -20.2% | 20% |
| mbCE1K.. | 26 | -11.4% | 23% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

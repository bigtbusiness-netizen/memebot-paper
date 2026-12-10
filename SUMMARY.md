# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-10 04:55 EET
- signals (a followed wallet opens a new coin): **269** | with price path: **255** of 300 needed | waiting ~95 min: 9 | no data: 5
- our entry = close of the minute they bought. Median price we pay vs theirs: **+3.0%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-9.9%** | -5.3% | -14.5% | 22% | -12.9% (n=3276) |
| +40% sell all, stop -20%, 20m | **-8.2%** | -3.5% | -12.9% | 29% | -10.2% (n=3276) |
| +100% half, trail 30%, stop -10%, 90m | **-3.6%** | +3.0% | -10.2% | 15% | -7.6% (n=3276) |
| hold 90m, stop -50% (no target) | **-20.4%** | -14.2% | -26.6% | 9% | -18.8% (n=3276) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 24 | -24.7% | 8% |
| 4fZFcK.. | 32 | +3.0% | 28% |
| 78N177.. | 63 | -24.7% | 5% |
| 7B9kAf.. | 5 | -20.2% | 20% |
| 7fcKWS.. | 26 | -11.4% | 23% |
| ALk1gE.. | 5 | -9.4% | 20% |
| AsrqY9.. | 26 | -11.4% | 23% |
| FESMnW.. | 43 | +15.6% | 49% |
| HEBov9.. | 5 | -20.2% | 20% |
| mbCE1K.. | 26 | -11.4% | 23% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

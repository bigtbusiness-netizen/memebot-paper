# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-10 02:55 EET
- signals (a followed wallet opens a new coin): **257** | with price path: **231** of 300 needed | waiting ~95 min: 21 | no data: 5
- our entry = close of the minute they bought. Median price we pay vs theirs: **+2.7%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-9.9%** | -2.9% | -16.9% | 23% | -13.2% (n=3017) |
| +40% sell all, stop -20%, 20m | **-8.0%** | -4.0% | -12.0% | 29% | -10.3% (n=3017) |
| +100% half, trail 30%, stop -10%, 90m | **-2.7%** | +4.2% | -9.5% | 16% | -7.7% (n=3017) |
| hold 90m, stop -50% (no target) | **-18.8%** | -13.6% | -24.0% | 10% | -20.7% (n=3017) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 22 | -23.2% | 9% |
| 4fZFcK.. | 28 | +7.6% | 32% |
| 78N177.. | 61 | -25.0% | 5% |
| 7B9kAf.. | 4 | -23.2% | 25% |
| 7fcKWS.. | 22 | -13.0% | 23% |
| ALk1gE.. | 5 | -9.4% | 20% |
| AsrqY9.. | 22 | -13.0% | 23% |
| FESMnW.. | 41 | +15.3% | 49% |
| HEBov9.. | 4 | -23.2% | 25% |
| mbCE1K.. | 22 | -13.0% | 23% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

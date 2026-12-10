# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-10 14:46 EET
- signals (a followed wallet opens a new coin): **313** | with price path: **285** of 300 needed | waiting ~95 min: 23 | no data: 5
- our entry = close of the minute they bought. Median price we pay vs theirs: **+2.7%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-8.9%** | -6.1% | -11.6% | 23% | -12.2% (n=4200) |
| +40% sell all, stop -20%, 20m | **-7.6%** | -4.0% | -11.1% | 31% | -10.0% (n=4200) |
| +100% half, trail 30%, stop -10%, 90m | **-3.4%** | +2.5% | -9.3% | 15% | -7.3% (n=4200) |
| hold 90m, stop -50% (no target) | **-18.2%** | -10.1% | -26.2% | 11% | -18.5% (n=4200) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 26 | -24.9% | 8% |
| 4fZFcK.. | 36 | +0.2% | 28% |
| 78N177.. | 67 | -24.6% | 4% |
| 7B9kAf.. | 5 | -20.2% | 20% |
| 7fcKWS.. | 26 | -11.4% | 23% |
| ALk1gE.. | 5 | -9.4% | 20% |
| AsrqY9.. | 26 | -11.4% | 23% |
| FESMnW.. | 63 | +14.2% | 46% |
| HEBov9.. | 5 | -20.2% | 20% |
| mbCE1K.. | 26 | -11.4% | 23% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

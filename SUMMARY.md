# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-10 06:50 EET
- signals (a followed wallet opens a new coin): **275** | with price path: **266** of 300 needed | waiting ~95 min: 4 | no data: 5
- our entry = close of the minute they bought. Median price we pay vs theirs: **+3.0%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-10.5%** | -4.6% | -16.4% | 21% | -13.0% (n=3534) |
| +40% sell all, stop -20%, 20m | **-8.4%** | -2.9% | -13.9% | 29% | -10.2% (n=3534) |
| +100% half, trail 30%, stop -10%, 90m | **-4.0%** | +3.7% | -11.7% | 15% | -7.6% (n=3534) |
| hold 90m, stop -50% (no target) | **-21.0%** | -8.8% | -33.3% | 9% | -18.8% (n=3534) |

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
| FESMnW.. | 44 | +14.3% | 48% |
| HEBov9.. | 5 | -20.2% | 20% |
| mbCE1K.. | 26 | -11.4% | 23% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

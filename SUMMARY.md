# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-09 20:44 EET
- signals (a followed wallet opens a new coin): **201** | with price path: **178** of 300 needed | waiting ~95 min: 20 | no data: 3
- our entry = close of the minute they bought. Median price we pay vs theirs: **+3.7%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-7.7%** | +0.4% | -15.8% | 23% | -12.9% (n=2302) |
| +40% sell all, stop -20%, 20m | **-5.3%** | -3.6% | -6.9% | 34% | -10.4% (n=2302) |
| +100% half, trail 30%, stop -10%, 90m | **-0.5%** | +7.6% | -8.6% | 17% | -7.7% (n=2302) |
| hold 90m, stop -50% (no target) | **-15.5%** | -6.2% | -24.8% | 10% | -19.9% (n=2302) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 17 | -26.0% | 6% |
| 4fZFcK.. | 24 | +10.3% | 33% |
| 78N177.. | 49 | -29.9% | 0% |
| 7B9kAf.. | 1 | -40.6% | 0% |
| 7fcKWS.. | 15 | -6.7% | 27% |
| ALk1gE.. | 5 | -9.4% | 20% |
| AsrqY9.. | 15 | -6.7% | 27% |
| FESMnW.. | 36 | +20.1% | 53% |
| HEBov9.. | 1 | -40.6% | 0% |
| mbCE1K.. | 15 | -6.7% | 27% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

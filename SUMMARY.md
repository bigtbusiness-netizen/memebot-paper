# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-09 21:14 EET
- signals (a followed wallet opens a new coin): **202** | with price path: **181** of 300 needed | waiting ~95 min: 18 | no data: 3
- our entry = close of the minute they bought. Median price we pay vs theirs: **+3.7%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-7.5%** | +0.5% | -15.4% | 23% | -12.9% (n=2350) |
| +40% sell all, stop -20%, 20m | **-5.3%** | -3.6% | -7.1% | 34% | -10.4% (n=2350) |
| +100% half, trail 30%, stop -10%, 90m | **-0.3%** | +7.5% | -7.9% | 18% | -7.8% (n=2350) |
| hold 90m, stop -50% (no target) | **-16.0%** | -6.1% | -25.8% | 9% | -19.7% (n=2350) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 17 | -26.0% | 6% |
| 4fZFcK.. | 24 | +10.3% | 33% |
| 78N177.. | 50 | -27.6% | 2% |
| 7B9kAf.. | 1 | -40.6% | 0% |
| 7fcKWS.. | 15 | -6.7% | 27% |
| ALk1gE.. | 5 | -9.4% | 20% |
| AsrqY9.. | 15 | -6.7% | 27% |
| FESMnW.. | 38 | +16.9% | 50% |
| HEBov9.. | 1 | -40.6% | 0% |
| mbCE1K.. | 15 | -6.7% | 27% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

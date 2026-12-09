# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-09 19:04 EET
- signals (a followed wallet opens a new coin): **181** | with price path: **158** of 300 needed | waiting ~95 min: 22 | no data: 1
- our entry = close of the minute they bought. Median price we pay vs theirs: **+5.0%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-6.0%** | -6.5% | -5.5% | 25% | -12.3% (n=2091) |
| +40% sell all, stop -20%, 20m | **-4.0%** | -4.9% | -3.1% | 37% | -10.0% (n=2091) |
| +100% half, trail 30%, stop -10%, 90m | **+0.8%** | +3.2% | -1.5% | 19% | -7.2% (n=2091) |
| hold 90m, stop -50% (no target) | **-13.9%** | -14.5% | -13.2% | 11% | -18.9% (n=2091) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 17 | -26.0% | 6% |
| 4fZFcK.. | 24 | +10.3% | 33% |
| 78N177.. | 33 | -33.1% | 0% |
| 7B9kAf.. | 1 | -40.6% | 0% |
| 7fcKWS.. | 15 | -6.7% | 27% |
| ALk1gE.. | 3 | -8.3% | 33% |
| AsrqY9.. | 15 | -6.7% | 27% |
| FESMnW.. | 34 | +21.9% | 53% |
| HEBov9.. | 1 | -40.6% | 0% |
| mbCE1K.. | 15 | -6.7% | 27% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

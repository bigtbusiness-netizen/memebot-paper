# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-09 18:34 EET
- signals (a followed wallet opens a new coin): **173** | with price path: **150** of 300 needed | waiting ~95 min: 22 | no data: 1
- our entry = close of the minute they bought. Median price we pay vs theirs: **+4.1%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-4.8%** | -8.5% | -1.1% | 26% | -12.4% (n=2050) |
| +40% sell all, stop -20%, 20m | **-3.6%** | -6.7% | -0.6% | 38% | -10.0% (n=2050) |
| +100% half, trail 30%, stop -10%, 90m | **+1.4%** | +1.3% | +1.6% | 19% | -7.1% (n=2050) |
| hold 90m, stop -50% (no target) | **-12.1%** | -16.6% | -7.5% | 11% | -19.0% (n=2050) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 17 | -26.0% | 6% |
| 4fZFcK.. | 24 | +10.3% | 33% |
| 78N177.. | 26 | -32.2% | 0% |
| 7B9kAf.. | 1 | -40.6% | 0% |
| 7fcKWS.. | 15 | -6.7% | 27% |
| ALk1gE.. | 3 | -8.3% | 33% |
| AsrqY9.. | 15 | -6.7% | 27% |
| FESMnW.. | 33 | +21.9% | 52% |
| HEBov9.. | 1 | -40.6% | 0% |
| mbCE1K.. | 15 | -6.7% | 27% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-09 00:02 EET
- signals (a followed wallet opens a new coin): **36** | with price path: **30** of 300 needed | waiting ~95 min: 6 | no data: 0
- our entry = close of the minute they bought. Median price we pay vs theirs: **+13.4%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-20.1%** | -31.9% | -8.4% | 17% | -22.5% (n=262) |
| +40% sell all, stop -20%, 20m | **-10.1%** | -11.5% | -8.7% | 27% | -11.2% (n=262) |
| +100% half, trail 30%, stop -10%, 90m | **-14.0%** | -15.8% | -12.1% | 7% | -11.6% (n=262) |
| hold 90m, stop -50% (no target) | **-40.8%** | -35.9% | -45.6% | 3% | -29.1% (n=262) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 5 | -38.0% | 0% |
| 78N177.. | 6 | -27.5% | 0% |
| 7B9kAf.. | 1 | -40.6% | 0% |
| 7fcKWS.. | 4 | -6.3% | 25% |
| ALk1gE.. | 1 | +8.4% | 100% |
| AsrqY9.. | 4 | -6.3% | 25% |
| FESMnW.. | 4 | -25.0% | 25% |
| HEBov9.. | 1 | -40.6% | 0% |
| mbCE1K.. | 4 | -6.3% | 25% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-08 23:32 EET
- signals (a followed wallet opens a new coin): **34** | with price path: **22** of 300 needed | waiting ~95 min: 12 | no data: 0
- our entry = close of the minute they bought. Median price we pay vs theirs: **+19.1%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-33.4%** | -36.5% | -30.4% | 0% | -21.7% (n=187) |
| +40% sell all, stop -20%, 20m | **-8.2%** | -9.9% | -6.5% | 27% | -12.0% (n=187) |
| +100% half, trail 30%, stop -10%, 90m | **-16.2%** | -16.7% | -15.7% | 0% | -11.2% (n=187) |
| hold 90m, stop -50% (no target) | **-39.9%** | -41.7% | -38.2% | 0% | -29.9% (n=187) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 5 | -38.0% | 0% |
| 78N177.. | 5 | -27.8% | 0% |
| 7B9kAf.. | 1 | -40.6% | 0% |
| 7fcKWS.. | 3 | -31.6% | 0% |
| AsrqY9.. | 3 | -31.6% | 0% |
| FESMnW.. | 1 | -40.6% | 0% |
| HEBov9.. | 1 | -40.6% | 0% |
| mbCE1K.. | 3 | -31.6% | 0% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

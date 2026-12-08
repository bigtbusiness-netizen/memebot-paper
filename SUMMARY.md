# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-08 23:02 EET
- signals (a followed wallet opens a new coin): **33** | with price path: **13** of 300 needed | waiting ~95 min: 20 | no data: 0
- our entry = close of the minute they bought. Median price we pay vs theirs: **+4.1%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-34.7%** | -38.5% | -31.4% | 0% | -20.1% (n=117) |
| +40% sell all, stop -20%, 20m | **-11.1%** | -17.5% | -5.7% | 23% | -11.1% (n=117) |
| +100% half, trail 30%, stop -10%, 90m | **-16.1%** | -17.5% | -14.9% | 0% | -10.1% (n=117) |
| hold 90m, stop -50% (no target) | **-39.3%** | -40.1% | -38.6% | 0% | -29.9% (n=117) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 5 | -38.0% | 0% |
| 78N177.. | 5 | -27.8% | 0% |
| 7B9kAf.. | 1 | -40.6% | 0% |
| FESMnW.. | 1 | -40.6% | 0% |
| HEBov9.. | 1 | -40.6% | 0% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

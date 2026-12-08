# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-08 22:32 EET
- signals (a followed wallet opens a new coin): **32** | with price path: **4** of 300 needed | waiting ~95 min: 28 | no data: 0
- our entry = close of the minute they bought. Median price we pay vs theirs: **+19.1%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-37.4%** | -34.3% | -40.6% | 0% | +3.7% (n=25) |
| +40% sell all, stop -20%, 20m | **-26.7%** | -26.7% | -26.7% | 0% | -2.3% (n=25) |
| +100% half, trail 30%, stop -10%, 90m | **-17.5%** | -17.5% | -17.5% | 0% | +8.6% (n=25) |
| hold 90m, stop -50% (no target) | **-35.7%** | -17.0% | -54.4% | 0% | +3.1% (n=25) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 2 | -34.3% | 0% |
| 78N177.. | 2 | -40.6% | 0% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

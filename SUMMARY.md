# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-08 22:02 EET
- signals (a followed wallet opens a new coin): **25** | with price path: **0** of 300 needed | waiting ~95 min: 25 | no data: 0
- our entry = close of the minute they bought. Median price we pay vs theirs: -
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-** | - | - | - | - (n=0) |
| +40% sell all, stop -20%, 20m | **-** | - | - | - | - (n=0) |
| +100% half, trail 30%, stop -10%, 90m | **-** | - | - | - | - (n=0) |
| hold 90m, stop -50% (no target) | **-** | - | - | - | - (n=0) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

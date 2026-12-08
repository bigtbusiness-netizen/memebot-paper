# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-09 00:32 EET
- signals (a followed wallet opens a new coin): **40** | with price path: **33** of 300 needed | waiting ~95 min: 7 | no data: 0
- our entry = close of the minute they bought. Median price we pay vs theirs: **+9.6%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-14.9%** | -30.8% | +0.1% | 21% | -20.0% (n=339) |
| +40% sell all, stop -20%, 20m | **-8.3%** | -11.6% | -5.1% | 30% | -10.2% (n=339) |
| +100% half, trail 30%, stop -10%, 90m | **-8.1%** | -15.7% | -1.0% | 12% | -9.5% (n=339) |
| hold 90m, stop -50% (no target) | **-22.4%** | -34.5% | -11.1% | 9% | -28.1% (n=339) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 5 | -38.0% | 0% |
| 78N177.. | 7 | -29.4% | 0% |
| 7B9kAf.. | 1 | -40.6% | 0% |
| 7fcKWS.. | 4 | -6.3% | 25% |
| ALk1gE.. | 1 | +8.4% | 100% |
| AsrqY9.. | 4 | -6.3% | 25% |
| FESMnW.. | 6 | +8.9% | 50% |
| HEBov9.. | 1 | -40.6% | 0% |
| mbCE1K.. | 4 | -6.3% | 25% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-09 22:45 EET
- signals (a followed wallet opens a new coin): **207** | with price path: **199** of 300 needed | waiting ~95 min: 5 | no data: 3
- our entry = close of the minute they bought. Median price we pay vs theirs: **+3.7%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-8.5%** | -1.4% | -15.5% | 23% | -13.0% (n=2544) |
| +40% sell all, stop -20%, 20m | **-6.1%** | -4.0% | -8.2% | 33% | -10.2% (n=2544) |
| +100% half, trail 30%, stop -10%, 90m | **-1.0%** | +5.9% | -7.7% | 17% | -7.6% (n=2544) |
| hold 90m, stop -50% (no target) | **-17.4%** | -8.4% | -26.4% | 9% | -20.0% (n=2544) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 20 | -21.5% | 10% |
| 4fZFcK.. | 26 | +10.7% | 35% |
| 78N177.. | 53 | -27.4% | 4% |
| 7B9kAf.. | 1 | -40.6% | 0% |
| 7fcKWS.. | 18 | -12.3% | 22% |
| ALk1gE.. | 5 | -9.4% | 20% |
| AsrqY9.. | 18 | -12.3% | 22% |
| FESMnW.. | 39 | +18.1% | 51% |
| HEBov9.. | 1 | -40.6% | 0% |
| mbCE1K.. | 18 | -12.3% | 22% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

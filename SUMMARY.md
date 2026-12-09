# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-09 13:23 EET
- signals (a followed wallet opens a new coin): **91** | with price path: **87** of 300 needed | waiting ~95 min: 4 | no data: 0
- our entry = close of the minute they bought. Median price we pay vs theirs: **+1.7%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-2.2%** | -6.2% | +1.7% | 28% | -12.3% (n=1689) |
| +40% sell all, stop -20%, 20m | **-3.7%** | -7.2% | -0.3% | 38% | -10.2% (n=1689) |
| +100% half, trail 30%, stop -10%, 90m | **+6.4%** | +2.0% | +10.8% | 23% | -7.1% (n=1689) |
| hold 90m, stop -50% (no target) | **-8.8%** | -12.2% | -5.5% | 13% | -19.9% (n=1689) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 17 | -26.0% | 6% |
| 4fZFcK.. | 10 | +9.4% | 30% |
| 78N177.. | 7 | -29.4% | 0% |
| 7B9kAf.. | 1 | -40.6% | 0% |
| 7fcKWS.. | 7 | -2.9% | 29% |
| ALk1gE.. | 3 | -8.3% | 33% |
| AsrqY9.. | 7 | -2.9% | 29% |
| FESMnW.. | 27 | +19.6% | 48% |
| HEBov9.. | 1 | -40.6% | 0% |
| mbCE1K.. | 7 | -2.9% | 29% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

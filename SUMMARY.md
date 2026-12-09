# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-09 21:44 EET
- signals (a followed wallet opens a new coin): **206** | with price path: **193** of 300 needed | waiting ~95 min: 10 | no data: 3
- our entry = close of the minute they bought. Median price we pay vs theirs: **+3.5%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-8.7%** | -0.5% | -16.7% | 23% | -13.1% (n=2419) |
| +40% sell all, stop -20%, 20m | **-5.8%** | -3.4% | -8.2% | 33% | -10.3% (n=2419) |
| +100% half, trail 30%, stop -10%, 90m | **-0.9%** | +6.6% | -8.4% | 17% | -7.8% (n=2419) |
| hold 90m, stop -50% (no target) | **-18.0%** | -7.6% | -28.3% | 9% | -20.0% (n=2419) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 19 | -26.5% | 5% |
| 4fZFcK.. | 24 | +10.3% | 33% |
| 78N177.. | 53 | -27.4% | 4% |
| 7B9kAf.. | 1 | -40.6% | 0% |
| 7fcKWS.. | 17 | -10.7% | 24% |
| ALk1gE.. | 5 | -9.4% | 20% |
| AsrqY9.. | 17 | -10.7% | 24% |
| FESMnW.. | 39 | +18.1% | 51% |
| HEBov9.. | 1 | -40.6% | 0% |
| mbCE1K.. | 17 | -10.7% | 24% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

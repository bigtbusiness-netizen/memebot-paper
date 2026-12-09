# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-10 00:15 EET
- signals (a followed wallet opens a new coin): **227** | with price path: **204** of 300 needed | waiting ~95 min: 20 | no data: 3
- our entry = close of the minute they bought. Median price we pay vs theirs: **+3.7%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-9.2%** | -2.3% | -16.2% | 23% | -13.3% (n=2659) |
| +40% sell all, stop -20%, 20m | **-6.6%** | -4.6% | -8.7% | 32% | -10.3% (n=2659) |
| +100% half, trail 30%, stop -10%, 90m | **-1.4%** | +5.2% | -7.9% | 17% | -7.7% (n=2659) |
| hold 90m, stop -50% (no target) | **-18.1%** | -8.9% | -27.3% | 9% | -20.6% (n=2659) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 22 | -23.2% | 9% |
| 4fZFcK.. | 28 | +7.6% | 32% |
| 78N177.. | 53 | -27.4% | 4% |
| 7B9kAf.. | 1 | -40.6% | 0% |
| 7fcKWS.. | 18 | -12.3% | 22% |
| ALk1gE.. | 5 | -9.4% | 20% |
| AsrqY9.. | 18 | -12.3% | 22% |
| FESMnW.. | 40 | +16.7% | 50% |
| HEBov9.. | 1 | -40.6% | 0% |
| mbCE1K.. | 18 | -12.3% | 22% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

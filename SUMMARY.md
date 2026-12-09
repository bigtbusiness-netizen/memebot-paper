# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-10 01:25 EET
- signals (a followed wallet opens a new coin): **238** | with price path: **215** of 300 needed | waiting ~95 min: 18 | no data: 5
- our entry = close of the minute they bought. Median price we pay vs theirs: **+3.7%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-9.6%** | -1.9% | -17.2% | 22% | -12.6% (n=2831) |
| +40% sell all, stop -20%, 20m | **-7.0%** | -4.6% | -9.3% | 31% | -10.2% (n=2831) |
| +100% half, trail 30%, stop -10%, 90m | **-1.8%** | +4.9% | -8.4% | 16% | -7.5% (n=2831) |
| hold 90m, stop -50% (no target) | **-17.7%** | -11.0% | -24.3% | 9% | -20.1% (n=2831) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 22 | -23.2% | 9% |
| 4fZFcK.. | 28 | +7.6% | 32% |
| 78N177.. | 59 | -25.0% | 5% |
| 7B9kAf.. | 3 | -32.2% | 0% |
| 7fcKWS.. | 18 | -12.3% | 22% |
| ALk1gE.. | 5 | -9.4% | 20% |
| AsrqY9.. | 18 | -12.3% | 22% |
| FESMnW.. | 41 | +15.3% | 49% |
| HEBov9.. | 3 | -32.2% | 0% |
| mbCE1K.. | 18 | -12.3% | 22% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

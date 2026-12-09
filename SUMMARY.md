# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-10 01:55 EET
- signals (a followed wallet opens a new coin): **250** | with price path: **222** of 300 needed | waiting ~95 min: 23 | no data: 5
- our entry = close of the minute they bought. Median price we pay vs theirs: **+3.2%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-9.1%** | -2.2% | -16.0% | 23% | -12.8% (n=2891) |
| +40% sell all, stop -20%, 20m | **-7.5%** | -4.4% | -10.6% | 30% | -10.1% (n=2891) |
| +100% half, trail 30%, stop -10%, 90m | **-2.3%** | +4.9% | -9.4% | 16% | -7.5% (n=2891) |
| hold 90m, stop -50% (no target) | **-18.1%** | -12.6% | -23.6% | 9% | -20.3% (n=2891) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 22 | -23.2% | 9% |
| 4fZFcK.. | 28 | +7.6% | 32% |
| 78N177.. | 60 | -24.8% | 5% |
| 7B9kAf.. | 3 | -32.2% | 0% |
| 7fcKWS.. | 20 | -10.3% | 25% |
| ALk1gE.. | 5 | -9.4% | 20% |
| AsrqY9.. | 20 | -10.3% | 25% |
| FESMnW.. | 41 | +15.3% | 49% |
| HEBov9.. | 3 | -32.2% | 0% |
| mbCE1K.. | 20 | -10.3% | 25% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-10 03:25 EET
- signals (a followed wallet opens a new coin): **262** | with price path: **244** of 300 needed | waiting ~95 min: 13 | no data: 5
- our entry = close of the minute they bought. Median price we pay vs theirs: **+3.2%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-9.7%** | -4.9% | -14.5% | 23% | -12.8% (n=3092) |
| +40% sell all, stop -20%, 20m | **-8.2%** | -3.5% | -13.0% | 29% | -10.2% (n=3092) |
| +100% half, trail 30%, stop -10%, 90m | **-3.5%** | +3.0% | -9.9% | 15% | -7.5% (n=3092) |
| hold 90m, stop -50% (no target) | **-20.1%** | -15.2% | -24.9% | 9% | -19.4% (n=3092) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 23 | -24.0% | 9% |
| 4fZFcK.. | 28 | +7.6% | 32% |
| 78N177.. | 62 | -24.8% | 5% |
| 7B9kAf.. | 5 | -20.2% | 20% |
| 7fcKWS.. | 25 | -11.5% | 24% |
| ALk1gE.. | 5 | -9.4% | 20% |
| AsrqY9.. | 25 | -11.5% | 24% |
| FESMnW.. | 41 | +15.3% | 49% |
| HEBov9.. | 5 | -20.2% | 20% |
| mbCE1K.. | 25 | -11.5% | 24% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

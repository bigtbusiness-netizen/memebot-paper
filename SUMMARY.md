# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-10 02:25 EET
- signals (a followed wallet opens a new coin): **252** | with price path: **228** of 300 needed | waiting ~95 min: 19 | no data: 5
- our entry = close of the minute they bought. Median price we pay vs theirs: **+3.0%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-9.5%** | -2.6% | -16.5% | 23% | -12.9% (n=2962) |
| +40% sell all, stop -20%, 20m | **-7.8%** | -3.8% | -11.7% | 30% | -10.1% (n=2962) |
| +100% half, trail 30%, stop -10%, 90m | **-2.5%** | +4.4% | -9.4% | 16% | -7.5% (n=2962) |
| hold 90m, stop -50% (no target) | **-18.4%** | -13.2% | -23.5% | 10% | -20.3% (n=2962) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 22 | -23.2% | 9% |
| 4fZFcK.. | 28 | +7.6% | 32% |
| 78N177.. | 61 | -25.0% | 5% |
| 7B9kAf.. | 4 | -23.2% | 25% |
| 7fcKWS.. | 21 | -11.7% | 24% |
| ALk1gE.. | 5 | -9.4% | 20% |
| AsrqY9.. | 21 | -11.7% | 24% |
| FESMnW.. | 41 | +15.3% | 49% |
| HEBov9.. | 4 | -23.2% | 25% |
| mbCE1K.. | 21 | -11.7% | 24% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

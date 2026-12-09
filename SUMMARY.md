# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-10 00:45 EET
- signals (a followed wallet opens a new coin): **232** | with price path: **209** of 300 needed | waiting ~95 min: 20 | no data: 3
- our entry = close of the minute they bought. Median price we pay vs theirs: **+3.5%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-9.1%** | -3.0% | -15.1% | 22% | -12.7% (n=2747) |
| +40% sell all, stop -20%, 20m | **-6.6%** | -5.0% | -8.2% | 32% | -10.2% (n=2747) |
| +100% half, trail 30%, stop -10%, 90m | **-1.4%** | +4.8% | -7.5% | 17% | -7.5% (n=2747) |
| hold 90m, stop -50% (no target) | **-17.9%** | -9.8% | -25.9% | 9% | -20.1% (n=2747) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 22 | -23.2% | 9% |
| 4fZFcK.. | 28 | +7.6% | 32% |
| 78N177.. | 58 | -25.3% | 5% |
| 7B9kAf.. | 1 | -40.6% | 0% |
| 7fcKWS.. | 18 | -12.3% | 22% |
| ALk1gE.. | 5 | -9.4% | 20% |
| AsrqY9.. | 18 | -12.3% | 22% |
| FESMnW.. | 40 | +16.7% | 50% |
| HEBov9.. | 1 | -40.6% | 0% |
| mbCE1K.. | 18 | -12.3% | 22% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

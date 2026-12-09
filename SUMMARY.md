# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-09 18:04 EET
- signals (a followed wallet opens a new coin): **169** | with price path: **137** of 300 needed | waiting ~95 min: 31 | no data: 1
- our entry = close of the minute they bought. Median price we pay vs theirs: **+4.1%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-5.3%** | -8.3% | -2.3% | 26% | -12.1% (n=1987) |
| +40% sell all, stop -20%, 20m | **-3.3%** | -7.1% | +0.4% | 39% | -9.9% (n=1987) |
| +100% half, trail 30%, stop -10%, 90m | **+3.2%** | +1.8% | +4.5% | 21% | -7.0% (n=1987) |
| hold 90m, stop -50% (no target) | **-9.4%** | -19.8% | +0.9% | 12% | -18.6% (n=1987) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 17 | -26.0% | 6% |
| 4fZFcK.. | 22 | +8.8% | 32% |
| 78N177.. | 18 | -31.5% | 0% |
| 7B9kAf.. | 1 | -40.6% | 0% |
| 7fcKWS.. | 14 | -12.5% | 21% |
| ALk1gE.. | 3 | -8.3% | 33% |
| AsrqY9.. | 14 | -12.5% | 21% |
| FESMnW.. | 33 | +21.9% | 52% |
| HEBov9.. | 1 | -40.6% | 0% |
| mbCE1K.. | 14 | -12.5% | 21% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

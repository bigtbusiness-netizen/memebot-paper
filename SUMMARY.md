# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-09 02:27 EET
- signals (a followed wallet opens a new coin): **56** | with price path: **42** of 300 needed | waiting ~95 min: 14 | no data: 0
- our entry = close of the minute they bought. Median price we pay vs theirs: **+4.1%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-5.4%** | -33.1% | +22.4% | 26% | -14.4% (n=575) |
| +40% sell all, stop -20%, 20m | **-6.7%** | -7.3% | -6.1% | 33% | -9.3% (n=575) |
| +100% half, trail 30%, stop -10%, 90m | **+2.4%** | -16.1% | +20.9% | 19% | -7.5% (n=575) |
| hold 90m, stop -50% (no target) | **-11.8%** | -39.3% | +15.7% | 12% | -19.7% (n=575) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 8 | -36.5% | 0% |
| 4fZFcK.. | 2 | +115.8% | 100% |
| 78N177.. | 7 | -29.4% | 0% |
| 7B9kAf.. | 1 | -40.6% | 0% |
| 7fcKWS.. | 4 | -6.3% | 25% |
| ALk1gE.. | 2 | -8.3% | 50% |
| AsrqY9.. | 4 | -6.3% | 25% |
| FESMnW.. | 9 | +23.8% | 56% |
| HEBov9.. | 1 | -40.6% | 0% |
| mbCE1K.. | 4 | -6.3% | 25% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-09 02:02 EET
- signals (a followed wallet opens a new coin): **44** | with price path: **40** of 300 needed | waiting ~95 min: 4 | no data: 0
- our entry = close of the minute they bought. Median price we pay vs theirs: **+6.0%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-4.0%** | -32.7% | +24.7% | 28% | -14.5% (n=519) |
| +40% sell all, stop -20%, 20m | **-5.8%** | -6.4% | -5.3% | 35% | -9.1% (n=519) |
| +100% half, trail 30%, stop -10%, 90m | **+3.4%** | -16.0% | +22.9% | 20% | -7.1% (n=519) |
| hold 90m, stop -50% (no target) | **-10.7%** | -38.5% | +17.1% | 12% | -19.0% (n=519) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 8 | -36.5% | 0% |
| 4fZFcK.. | 2 | +115.8% | 100% |
| 78N177.. | 7 | -29.4% | 0% |
| 7B9kAf.. | 1 | -40.6% | 0% |
| 7fcKWS.. | 4 | -6.3% | 25% |
| ALk1gE.. | 1 | +8.4% | 100% |
| AsrqY9.. | 4 | -6.3% | 25% |
| FESMnW.. | 8 | +31.8% | 62% |
| HEBov9.. | 1 | -40.6% | 0% |
| mbCE1K.. | 4 | -6.3% | 25% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

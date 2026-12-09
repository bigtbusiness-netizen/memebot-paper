# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-09 16:34 EET
- signals (a followed wallet opens a new coin): **141** | with price path: **101** of 300 needed | waiting ~95 min: 40 | no data: 0
- our entry = close of the minute they bought. Median price we pay vs theirs: **+1.7%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-1.9%** | -7.9% | +4.0% | 28% | -11.8% (n=1855) |
| +40% sell all, stop -20%, 20m | **-4.4%** | -8.5% | -0.4% | 37% | -10.1% (n=1855) |
| +100% half, trail 30%, stop -10%, 90m | **+5.4%** | +1.4% | +9.4% | 23% | -6.9% (n=1855) |
| hold 90m, stop -50% (no target) | **-8.4%** | -16.9% | -0.1% | 13% | -17.6% (n=1855) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 17 | -26.0% | 6% |
| 4fZFcK.. | 17 | +2.1% | 24% |
| 78N177.. | 7 | -29.4% | 0% |
| 7B9kAf.. | 1 | -40.6% | 0% |
| 7fcKWS.. | 8 | -5.5% | 25% |
| ALk1gE.. | 3 | -8.3% | 33% |
| AsrqY9.. | 8 | -5.5% | 25% |
| FESMnW.. | 31 | +21.3% | 52% |
| HEBov9.. | 1 | -40.6% | 0% |
| mbCE1K.. | 8 | -5.5% | 25% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

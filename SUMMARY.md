# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-09 17:04 EET
- signals (a followed wallet opens a new coin): **152** | with price path: **115** of 300 needed | waiting ~95 min: 37 | no data: 0
- our entry = close of the minute they bought. Median price we pay vs theirs: **+3.2%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-2.9%** | -6.9% | +1.0% | 27% | -12.0% (n=1887) |
| +40% sell all, stop -20%, 20m | **-4.0%** | -7.5% | -0.6% | 37% | -10.0% (n=1887) |
| +100% half, trail 30%, stop -10%, 90m | **+4.2%** | +2.8% | +5.5% | 22% | -7.0% (n=1887) |
| hold 90m, stop -50% (no target) | **-13.6%** | -20.2% | -7.1% | 11% | -17.9% (n=1887) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 17 | -26.0% | 6% |
| 4fZFcK.. | 19 | +9.8% | 32% |
| 78N177.. | 8 | -30.8% | 0% |
| 7B9kAf.. | 1 | -40.6% | 0% |
| 7fcKWS.. | 11 | -13.7% | 18% |
| ALk1gE.. | 3 | -8.3% | 33% |
| AsrqY9.. | 11 | -13.7% | 18% |
| FESMnW.. | 33 | +21.9% | 52% |
| HEBov9.. | 1 | -40.6% | 0% |
| mbCE1K.. | 11 | -13.7% | 18% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

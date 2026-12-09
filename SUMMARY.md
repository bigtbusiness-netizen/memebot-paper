# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-09 20:14 EET
- signals (a followed wallet opens a new coin): **196** | with price path: **172** of 300 needed | waiting ~95 min: 23 | no data: 1
- our entry = close of the minute they bought. Median price we pay vs theirs: **+4.0%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-7.0%** | -3.8% | -10.2% | 24% | -12.7% (n=2233) |
| +40% sell all, stop -20%, 20m | **-4.8%** | -4.1% | -5.5% | 35% | -10.2% (n=2233) |
| +100% half, trail 30%, stop -10%, 90m | **-0.0%** | +4.5% | -4.5% | 18% | -7.5% (n=2233) |
| hold 90m, stop -50% (no target) | **-14.9%** | -12.0% | -17.8% | 10% | -19.6% (n=2233) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 17 | -26.0% | 6% |
| 4fZFcK.. | 24 | +10.3% | 33% |
| 78N177.. | 45 | -30.2% | 0% |
| 7B9kAf.. | 1 | -40.6% | 0% |
| 7fcKWS.. | 15 | -6.7% | 27% |
| ALk1gE.. | 4 | -9.2% | 25% |
| AsrqY9.. | 15 | -6.7% | 27% |
| FESMnW.. | 35 | +21.9% | 54% |
| HEBov9.. | 1 | -40.6% | 0% |
| mbCE1K.. | 15 | -6.7% | 27% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

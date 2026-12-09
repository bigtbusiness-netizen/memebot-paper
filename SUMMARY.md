# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-09 17:34 EET
- signals (a followed wallet opens a new coin): **163** | with price path: **124** of 300 needed | waiting ~95 min: 39 | no data: 0
- our entry = close of the minute they bought. Median price we pay vs theirs: **+3.2%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-5.4%** | -9.6% | -1.3% | 25% | -12.3% (n=1938) |
| +40% sell all, stop -20%, 20m | **-3.9%** | -8.2% | +0.4% | 38% | -10.0% (n=1938) |
| +100% half, trail 30%, stop -10%, 90m | **+2.6%** | +1.2% | +4.1% | 20% | -7.1% (n=1938) |
| hold 90m, stop -50% (no target) | **-15.9%** | -23.0% | -8.8% | 10% | -18.2% (n=1938) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 17 | -26.0% | 6% |
| 4fZFcK.. | 20 | +7.3% | 30% |
| 78N177.. | 13 | -32.4% | 0% |
| 7B9kAf.. | 1 | -40.6% | 0% |
| 7fcKWS.. | 12 | -15.9% | 17% |
| ALk1gE.. | 3 | -8.3% | 33% |
| AsrqY9.. | 12 | -15.9% | 17% |
| FESMnW.. | 33 | +21.9% | 52% |
| HEBov9.. | 1 | -40.6% | 0% |
| mbCE1K.. | 12 | -15.9% | 17% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

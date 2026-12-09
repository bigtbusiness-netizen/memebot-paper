# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-09 15:04 EET
- signals (a followed wallet opens a new coin): **104** | with price path: **91** of 300 needed | waiting ~95 min: 13 | no data: 0
- our entry = close of the minute they bought. Median price we pay vs theirs: **+1.7%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **+0.4%** | -7.0% | +7.7% | 30% | -12.4% (n=1773) |
| +40% sell all, stop -20%, 20m | **-3.6%** | -7.7% | +0.4% | 38% | -10.2% (n=1773) |
| +100% half, trail 30%, stop -10%, 90m | **+7.4%** | +1.2% | +13.4% | 24% | -7.2% (n=1773) |
| hold 90m, stop -50% (no target) | **-6.1%** | -13.1% | +0.8% | 14% | -19.5% (n=1773) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 17 | -26.0% | 6% |
| 4fZFcK.. | 12 | +14.3% | 33% |
| 78N177.. | 7 | -29.4% | 0% |
| 7B9kAf.. | 1 | -40.6% | 0% |
| 7fcKWS.. | 7 | -2.9% | 29% |
| ALk1gE.. | 3 | -8.3% | 33% |
| AsrqY9.. | 7 | -2.9% | 29% |
| FESMnW.. | 29 | +23.4% | 52% |
| HEBov9.. | 1 | -40.6% | 0% |
| mbCE1K.. | 7 | -2.9% | 29% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

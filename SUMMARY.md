# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-09 01:32 EET
- signals (a followed wallet opens a new coin): **43** | with price path: **35** of 300 needed | waiting ~95 min: 8 | no data: 0
- our entry = close of the minute they bought. Median price we pay vs theirs: **+4.1%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-8.3%** | -31.3% | +13.5% | 26% | -16.3% (n=467) |
| +40% sell all, stop -20%, 20m | **-6.2%** | -9.3% | -3.2% | 34% | -9.2% (n=467) |
| +100% half, trail 30%, stop -10%, 90m | **-1.2%** | -15.8% | +12.5% | 17% | -8.4% (n=467) |
| hold 90m, stop -50% (no target) | **-15.0%** | -35.7% | +4.5% | 11% | -21.0% (n=467) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 5 | -38.0% | 0% |
| 78N177.. | 7 | -29.4% | 0% |
| 7B9kAf.. | 1 | -40.6% | 0% |
| 7fcKWS.. | 4 | -6.3% | 25% |
| ALk1gE.. | 1 | +8.4% | 100% |
| AsrqY9.. | 4 | -6.3% | 25% |
| FESMnW.. | 8 | +31.8% | 62% |
| HEBov9.. | 1 | -40.6% | 0% |
| mbCE1K.. | 4 | -6.3% | 25% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

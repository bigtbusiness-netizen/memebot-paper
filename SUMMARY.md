# Copy-trade study — following 10 frozen wallets (paper, no trades)

- updated: 2026-12-10 01:09 EET
- signals (a followed wallet opens a new coin): **236** | with price path: **211** of 300 needed | waiting ~95 min: 20 | no data: 5
- our entry = close of the minute they bought. Median price we pay vs theirs: **+3.3%**
- results are AFTER costs on a $50 trade (4% per side + network fees). Stop counted first when both hit in one minute.

| exit plan | all signals | older half | newer half | win rate | control (other smart wallets) |
|---|---|---|---|---|---|
| old bot rule: +100% half, trail 30%, stop -35%, 45m | **-9.2%** | -2.1% | -16.3% | 22% | -12.8% (n=2794) |
| +40% sell all, stop -20%, 20m | **-6.7%** | -4.7% | -8.7% | 31% | -10.1% (n=2794) |
| +100% half, trail 30%, stop -10%, 90m | **-1.5%** | +4.6% | -7.5% | 17% | -7.6% (n=2794) |
| hold 90m, stop -50% (no target) | **-17.2%** | -10.2% | -24.1% | 9% | -20.3% (n=2794) |

## Per wallet (exit plan 1)

| wallet | signals | avg result | win rate |
|---|---|---|---|
| 2mHw5m.. | 22 | -23.2% | 9% |
| 4fZFcK.. | 28 | +7.6% | 32% |
| 78N177.. | 59 | -25.0% | 5% |
| 7B9kAf.. | 1 | -40.6% | 0% |
| 7fcKWS.. | 18 | -12.3% | 22% |
| ALk1gE.. | 5 | -9.4% | 20% |
| AsrqY9.. | 18 | -12.3% | 22% |
| FESMnW.. | 41 | +15.3% | 49% |
| HEBov9.. | 1 | -40.6% | 0% |
| mbCE1K.. | 18 | -12.3% | 22% |

Kill rule (fixed 2026-12-08): at 300 signals, if no exit plan is clearly positive on BOTH halves, the idea is dropped.

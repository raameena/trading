# Technology historical backtest report

**Portfolio simulation:** 2024-11-22 to 2026-11-27 (504 trading sessions, approximately two years).
**Separate historical asset statistics:** 2020-01-02 to 2026-11-27.
**Starting capital in each hypothetical simulation:** $1,100. **Additional contributions:** $250 every 10 trading sessions.
**Source:** Yahoo Finance. Historical results, not future forecasts.

## Portfolio strategy results

| Portfolio | Strategy | Ending value | Deposits | Net profit before tax | TWR | Maximum drawdown | Volatility | Trades |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Tech1 | A | $15,064.45 | $13,600.00 | $1,464.45 | 30.6% | -16.1% | 17.3% | 85 |
| Tech1 | B | $14,972.95 | $13,600.00 | $1,372.95 | 28.2% | -19.0% | 20.5% | 255 |
| Tech1 | C | $14,951.98 | $13,600.00 | $1,351.98 | 23.9% | -18.0% | 17.5% | 268 |
| Tech2 | A | $16,136.17 | $13,600.00 | $2,536.17 | 47.2% | -20.0% | 21.3% | 69 |
| Tech2 | B | $16,216.06 | $13,600.00 | $2,616.06 | 47.1% | -22.0% | 24.7% | 255 |
| Tech2 | C | $15,123.09 | $13,600.00 | $1,523.09 | 34.2% | -24.8% | 21.9% | 274 |
| Tech3 | A | $17,113.59 | $13,600.00 | $3,513.59 | 54.0% | -17.2% | 20.5% | 97 |
| Tech3 | B | $16,972.80 | $13,600.00 | $3,372.80 | 50.7% | -21.6% | 23.5% | 255 |
| Tech3 | C | $15,288.71 | $13,600.00 | $1,688.71 | 30.9% | -19.5% | 20.6% | 281 |
| Core | A | $15,452.49 | $13,600.00 | $1,852.49 | 34.6% | -11.7% | 14.3% | 22 |
| Core | B | $15,361.05 | $13,600.00 | $1,761.05 | 32.2% | -17.7% | 18.2% | 153 |
| Core | C | $15,003.27 | $13,600.00 | $1,403.27 | 26.4% | -16.9% | 16.6% | 156 |

## Individual asset history

| Ticker | 1Y historical median | 2Y historical median | Volatility | Max drawdown | Frequency of 10% dip within 3M | Median completed recovery (sessions) |
|---|---:|---:|---:|---:|---:|---:|
| ANET | 55.5% | 117.3% | 47.8% | -50.4% | 84.1% | 45.0 |
| CRWD | 42.1% | 79.9% | 54.4% | -67.7% | 90.7% | 34.5 |
| FZILX | 14.3% | 22.8% | 18.3% | -34.4% | 21.6% | 127.0 |
| MSFT | 20.3% | 32.1% | 30.4% | -37.1% | 49.3% | 164.5 |
| NVDA | 72.9% | 153.5% | 53.3% | -66.3% | 83.4% | 49.0 |
| QQQ | 25.3% | 46.5% | 25.2% | -35.1% | 39.7% | 80.5 |
| SOXX | 39.3% | 55.5% | 40.3% | -45.8% | 68.3% | 43.5 |
| TSM | 45.3% | 101.5% | 40.1% | -56.5% | 72.1% | 66.5 |
| VOO | 18.4% | 37.4% | 20.2% | -34.0% | 19.3% | 120.0 |

## Interpretation notes

- **Each experiment is separate.** The account starts with $1,100, but total deposits also include recurring $250 contributions; do not confuse total deposits with the starting investment.
- **TWR** measures invested strategy growth largely independently of deposits; **net profit** is ending value minus total deposits and is not the same as TWR.
- Recovery durations exclude ongoing drawdowns. Check unresolved dips in asset_metrics.csv.
- Repeating overlapping historical windows does **not** establish reliable probabilities for future dips.
- No taxes, interest on idle cash, commissions, bid-ask spreads, live forecasting, or macroeconomic adjustments are modeled.
- A 2-3-year investment deadline means even a high long-run median return could coexist with a large loss at withdrawal.
- Compare A/B/C within each portfolio, and compare added-stock portfolios with Core under the same strategy.
- **Do not treat the largest backtested winner as an approved investment.** Forward testing and valuation checks are still required.

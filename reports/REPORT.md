# Technology historical backtest report

**Price dates:** 2020-01-02 to 2026-11-27 (1736 trading sessions).
**Source:** Yahoo Finance. Historical results, not future forecasts.

## Portfolio strategy results

| Portfolio | Strategy | Ending value | Deposits | Net profit before tax | TWR | Maximum drawdown | Volatility | Trades |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Tech1 | A | $99,026.52 | $44,350.00 | $54,676.52 | 312.6% | -35.5% | 26.8% | 364 |
| Tech1 | B | $100,878.96 | $44,350.00 | $56,528.96 | 337.4% | -37.9% | 27.9% | 870 |
| Tech1 | C | $95,338.66 | $44,350.00 | $50,988.66 | 371.3% | -36.8% | 23.8% | 928 |
| Tech2 | A | $86,978.85 | $44,350.00 | $42,628.85 | 201.4% | -31.6% | 23.6% | 384 |
| Tech2 | B | $88,428.77 | $44,350.00 | $44,078.77 | 218.3% | -34.6% | 24.8% | 870 |
| Tech2 | C | $76,664.45 | $44,350.00 | $32,314.45 | 212.1% | -38.1% | 21.6% | 932 |
| Tech3 | A | $111,437.05 | $44,350.00 | $67,087.05 | 379.5% | -30.2% | 25.8% | 402 |
| Tech3 | B | $111,793.79 | $44,350.00 | $67,443.79 | 389.0% | -32.6% | 26.6% | 870 |
| Tech3 | C | $84,801.64 | $44,350.00 | $40,451.64 | 294.9% | -31.9% | 22.3% | 950 |
| Core | A | $73,577.12 | $44,350.00 | $29,227.12 | 136.0% | -28.6% | 19.1% | 169 |
| Core | B | $73,965.93 | $44,350.00 | $29,615.93 | 142.3% | -31.6% | 20.4% | 522 |
| Core | C | $71,086.72 | $44,350.00 | $26,736.72 | 174.8% | -30.7% | 18.3% | 536 |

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

- **TWR** measures invested strategy growth largely independently of deposits; **net profit** is ending value minus total deposits and is not the same as TWR.
- Recovery durations exclude ongoing drawdowns. Check unresolved dips in asset_metrics.csv.
- Repeating overlapping historical windows does **not** establish reliable probabilities for future dips.
- No taxes, interest on idle cash, commissions, bid-ask spreads, live forecasting, or macroeconomic adjustments are modeled.
- A 2-3-year investment deadline means even a high long-run median return could coexist with a large loss at withdrawal.
- Compare A/B/C within each portfolio, and compare added-stock portfolios with Core under the same strategy.
- **Do not treat the largest backtested winner as an approved investment.** Forward testing and valuation checks are still required.

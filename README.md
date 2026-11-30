# Trading research: Tech portfolios

**Paper-only historical simulation, not brokerage execution.** No API keys or real orders.

| Group | Shared holdings | Added investments |
|---|---|---|
| Tech1 | FZILX, VOO, QQQ | MSFT, NVDA |
| Tech2 | FZILX, VOO, QQQ | SOXX, TSM |
| Tech3 | FZILX, VOO, QQQ | CRWD, ANET |
| Core | FZILX, VOO, QQQ | Benchmark |

Each of the three groups and the Core benchmark is tested under three rules: **A** buys additional shares during >=10% drawdowns, **B** invests on a fixed contribution schedule, and **C** sells after a >=15% drawdown and reenters after a >=5% rebound from the subsequent low. Every experiment starts invested. Signals use prior-day adjusted closes and orders are modeled at the next session's adjusted close. These are arbitrary research hypotheses, **not optimized recommendations**.

Assumed weights: 25% FZILX, 25% VOO, 25% QQQ, 12.5% each added position (core-only benchmark equal weights). Adjust in config.json. Each backtest independently gets the same initial contribution and deposits; never add simulated account balances together.

## Simulation capital and time window

- **Starting amount: $1,100 per hypothetical portfolio.** This is not $11,000.
- **Time horizon: the latest 504 trading sessions (approximately two years)** for bot comparisons, rather than the full 2020-to-present interval.
- **Additional contributions:** $250 every 10 trading sessions, separate from the initial $1,100. Over 504 sessions this amounts to $13,600 total contributed ($1,100 + 50 × $250), if data is complete.
- Longer historical data since 2020 is retained for standalone asset statistics. These rolling historical statistics should not be mistaken for the two-year portfolio backtest.
- This is a single latest-two-year historical window, not yet a walk-forward study across every possible two-year entry date.

## Run on your Mac

```bash
git pull origin main
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python bot.py
python report.py
```

Windows virtual environment activation: `.venv\\Scripts\\activate`.

If Yahoo Finance is unavailable, use a CSV with a Date index and **adjusted close** columns: `FZILX,VOO,QQQ,MSFT,NVDA,SOXX,TSM,CRWD,ANET`:

```bash
python bot.py --csv adjusted_prices.csv
python report.py
```

## What you get

- `reports/portfolio_summary.csv`: Nine main bot cases, three core benchmark cases, and 27 individual ticker-strategy cases; contributions, ending value, profit, TWR, drawdowns, volatility, trade counts and cash.
- `reports/asset_metrics.csv`: historical return distributions for 1M/3M/6M/1Y/2Y; loss and 20%/40% target frequencies; volatility, 3-month dip frequencies and 10% drawdown recovery observations.
- `reports/strategy_comparison.csv`: each ticker compared under all three approaches.
- `reports/portfolio_daily_values.csv`, `portfolio_trades.csv`, `correlation.csv`, `run_metadata.json`: audit trail.
- `reports/REPORT.md`: plain-language summary after running `report.py`.

Statistics are **historical**, not predictions or probability guarantees. Adjusted closes approximate total return; FZILX is a mutual fund with one daily NAV. This simulation permits fractional shares and ignores taxes, spreads, market impact and interest on idle cash. Rolling samples overlap. Recovered-dip calculations exclude unresolved dips. There is selection bias from choosing surviving tickers today. Real execution will differ. No validated economic/news forecasting model has been implemented.

The config starts at a **hypothetical $1,100** and adds **$250 every 10 trading sessions**. Set `backtest_sessions` to choose the number of trading sessions in the portfolio study. Change these values to suit the experiment; changing them does not invest money.

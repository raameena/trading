"""Rolling 2/3/5-month PAPER-ONLY backtests, using existing bot.py strategy rules.

Run: python rolling.py
Optional: python rolling.py --csv adjusted_prices.csv --step 21

Each window restarts with $1,100 and biweekly $250 contributions. Monthly-spaced
historical start dates are sampled without using future returns for decisions.
Overlapping windows are not statistically independent or forecasts.
"""
import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd

from bot import prices_load, simulate

HORIZONS = {"2m": 42, "3m": 63, "5m": 105}
TARGETS = (0.10, 0.20, 0.40, 0.60, 1.00)
PORTFOLIO_NAMES = ("Core", "Tech1", "Tech2", "Tech3")


def generate_windows(prices, config, step=21):
    if step < 1:
        raise ValueError("step must be >=1 trading session")
    records = []
    for label, sessions in HORIZONS.items():
        # Exact session counts, with starts spaced approximately one month apart.
        # Includes the latest available start even if off-grid.
        starts = list(range(0, len(prices) - sessions + 1, step))
        last = len(prices) - sessions
        if last not in starts:
            starts.append(last)
        for start in starts:
            piece = prices.iloc[start:start + sessions]
            for portfolio in PORTFOLIO_NAMES:
                weights = config["portfolios"][portfolio]
                for strategy in "ABC":
                    daily, trades, result = simulate(piece, weights, strategy, config)
                    rec = {
                        "horizon": label,
                        "sessions": sessions,
                        "start": str(piece.index[0].date()),
                        "end": str(piece.index[-1].date()),
                        "portfolio": portfolio,
                        "strategy": strategy,
                        "bot": portfolio + "_" + strategy,
                        **result,
                        "start_capital": config["initial_cash"],
                    }
                    # Crucially: do not confuse portfolio return with simple
                    # ending wealth / total deposits - 1.
                    rec["gain_over_deposits"] = result["profit_over_contributions"]
                    rec["twr"] = result["time_weighted_return"]
                    rec["net_loss"] = bool(result["profit"] < -0.005)  # Ignore sub-cent floating-point noise
                    for target in TARGETS:
                        code = str(int(target * 100))
                        rec["hit_profit_" + code] = bool(rec["gain_over_deposits"] >= target)
                        rec["hit_twr_" + code] = bool(rec["twr"] >= target)
                    records.append(rec)
    return pd.DataFrame.from_records(records)


def aggregate(windows):
    rows = []
    for (horizon, portfolio, strategy), g in windows.groupby(
        ["horizon", "portfolio", "strategy"], sort=False
    ):
        g = g.sort_values("start")
        row = {
            "horizon": horizon,
            "portfolio": portfolio,
            "strategy": strategy,
            "bot": portfolio + "_" + strategy,
            "windows": len(g),
            "initial_cash": float(g["start_capital"].iloc[0]),
            "deposits_per_window": float(g["contributed"].iloc[0]),
            "median_final_balance": g["ending_value"].median(),
            "median_profit": g["profit"].median(),
            "best_profit": g["profit"].max(),
            "worst_profit": g["profit"].min(),
            "median_gain_over_deposits": g["gain_over_deposits"].median(),
            "p10_gain_over_deposits": g["gain_over_deposits"].quantile(0.1),
            "p90_gain_over_deposits": g["gain_over_deposits"].quantile(0.9),
            "median_time_weighted_return": g["twr"].median(),
            "worst_max_drawdown": g["max_drawdown"].min(),
            "median_max_drawdown": g["max_drawdown"].median(),
            "loss_frequency": g["net_loss"].mean(),
            "latest_final_balance": g.iloc[-1]["ending_value"],
            "latest_profit": g.iloc[-1]["profit"],
            "latest_window_start": g.iloc[-1]["start"],
            "latest_window_end": g.iloc[-1]["end"],
        }
        for target in TARGETS:
            code = str(int(target * 100))
            row["frequency_profit_" + code] = g["hit_profit_" + code].mean()
            row["frequency_twr_" + code] = g["hit_twr_" + code].mean()
        rows.append(row)
    return pd.DataFrame(rows)


def usd(value):
    return "${:,.0f}".format(value)


def pct(value):
    return "{:.1%}".format(value)


def write_report(summary, windows, config, prices, directory, step):
    lines = [
        "# Rolling 2-, 3-, and 5-month technology-bot research",
        "",
        "**Historical research only. This is not a forecast or a live trade.**",
        "",
        "Data: adjusted prices from " + str(prices.index[0].date()) + " to " +
        str(prices.index[-1].date()) + ". Tested monthly-spaced start dates" +
        f" (every {step} trading sessions), plus the latest possible start.",
        "",
        f"Each independent scenario starts with **{usd(config['initial_cash'])}** and " +
        f"receives **{usd(config['contribution'])}** every " +
        f"{config['contribution_every_sessions']} trading sessions (roughly biweekly).",
        "Portfolio amounts are hypothetical and are **not pooled** across bots.",
        "",
        "**Definitions:** profit = final balance minus all contributions; " +
        "gain over deposits = profit / contributions; time-weighted return " +
        "measures growth after approximately removing external cash-flow effects. " +
        "All three measures answer different questions.",
        "",
        "## Results by horizon",
        "",
    ]
    for horizon in HORIZONS:
        section = summary[summary.horizon == horizon].sort_values(
            "median_profit", ascending=False
        )
        deposits = section.deposits_per_window.iloc[0]
        lines += [
            "### " + horizon.upper() + f" — {usd(deposits)} contributed per scenario",
            "",
            "| Bot | Median final | Median profit | Worst profit | " +
            "Historical loss frequency | Worst drawdown | " +
            "20%+ profit frequency | 40%+ profit frequency |",
            "|---|---:|---:|---:|---:|---:|---:|---:|",
        ]
        for _, r in section.iterrows():
            lines.append(
                f"| {r.bot} | {usd(r.median_final_balance)} | {usd(r.median_profit)} | " +
                f"{usd(r.worst_profit)} | {pct(r.loss_frequency)} | " +
                f"{pct(r.worst_max_drawdown)} | " +
                f"{pct(r.frequency_profit_20)} | {pct(r.frequency_profit_40)} |"
            )
        winner = section.iloc[0]
        lines += [
            "",
            "**Highest median dollar profit:** " + winner.bot +
            f" ({usd(winner.median_profit)} across {int(winner.windows)} windows).",
            "",
        ]
    lines += [
        "## Higher-return target frequencies",
        "",
        "These targets are **profits relative to all deposited money**, not asset price " +
        "returns. For separate time-weighted-return target frequencies, open " +
        "`rolling_summary.csv` and inspect columns beginning with `frequency_twr_`.",
        "",
        "| Horizon | Bot | +10% | +20% | +40% | +60% | +100% |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]
    for _, r in summary.sort_values(["horizon", "portfolio", "strategy"]).iterrows():
        lines.append("| " + str(r.horizon) + " | " + r.bot + " | " +
                     " | ".join(pct(r["frequency_profit_" + str(n)])
                                for n in (10, 20, 40, 60, 100)) + " |")
    lines += [
        "",
        "## Latest-window balances (historical replay, not upcoming months)",
        "",
        "| Horizon | Bot | Start | End | Deposits | Final | Profit |",
        "|---|---|---|---|---:|---:|---:|",
    ]
    for _, r in summary.sort_values(["horizon", "portfolio", "strategy"]).iterrows():
        lines.append(f"| {r.horizon} | {r.bot} | {r.latest_window_start} | " +
                     f"{r.latest_window_end} | {usd(r.deposits_per_window)} | " +
                     f"{usd(r.latest_final_balance)} | {usd(r.latest_profit)} |")
    lines += [
        "",
        "## Interpretation and limitations",
        "",
        "- Multiple windows overlap substantially; their hit frequencies are " +
        "**descriptive historical sample rates**, not independent-event probabilities.",
        "- Windows are chosen approximately monthly, not randomly. " +
        "Different sampling grids may change the observed frequencies.",
        "- Strong historic winners were selected using today's knowledge, " +
        "introducing survivorship/selection bias.",
        "- Zero trading fees are configured. The model excludes taxes, " +
        "bid-ask spreads, idle-cash interest and possible trade restrictions.",
        "- Strategy A waits for dips and may end some windows holding cash. " +
        "Strategy C sells and reenters; a short horizon makes its timing especially uncertain.",
        "- The worst observed drawdown is not a bound on possible future losses.",
        "- $1,100 plus $250 biweekly means 2m/3m/5m total deposits of " +
        "$2,100/$2,600/$3,600 in this trading-session approximation.",
        "- The latest window in each group ends on the newest historical date, " +
        "**not** in February or April of next year.",
        "",
    ]
    (directory / "ROLLING_REPORT.md").write_text("\n".join(lines) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", default="config.json")
    parser.add_argument("--csv", help="Local adjusted-close CSV instead of Yahoo")
    parser.add_argument("--out", default="reports")
    parser.add_argument("--step", type=int, default=21,
                        help="Spacing of historical starts in trading sessions")
    args = parser.parse_args()
    config = json.loads(Path(args.config).read_text())
    prices = prices_load(config, args.csv)
    windows = generate_windows(prices, config, args.step)
    summary = aggregate(windows)
    out = Path(args.out)
    out.mkdir(exist_ok=True, parents=True)
    windows.to_csv(out / "rolling_windows.csv", index=False)
    summary.to_csv(out / "rolling_summary.csv", index=False)
    write_report(summary, windows, config, prices, out, args.step)
    print("Historical windows tested:", len(windows))
    for horizon in HORIZONS:
        g = summary[(summary.horizon == horizon) &
                    (summary.portfolio != "Core")]
        print(horizon, "highest median dollar profit:",
              g.loc[g.median_profit.idxmax(), "bot"])
    print("Saved:", out / "ROLLING_REPORT.md",
          out / "rolling_summary.csv", out / "rolling_windows.csv")


if __name__ == "__main__":
    main()

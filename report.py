"""Convert backtest output to an audit-friendly Markdown research report."""
from pathlib import Path
import pandas as pd
import json
def fmt(x,kind="pct"):
    if pd.isna(x):return "n/a"
    return f"{x:.1%}" if kind=="pct" else f"${x:,.2f}"
def main():
    root=Path("reports")
    s=pd.read_csv(root/"portfolio_summary.csv")
    a=pd.read_csv(root/"asset_metrics.csv")
    m=json.loads((root/"run_metadata.json").read_text())
    lines=["# Technology historical backtest report","",
        f"**Portfolio simulation:** {m['first']} to {m['last']} ({m['observations']} trading sessions, approximately two years).",
        f"**Separate historical asset statistics:** {m.get('history_first',m['first'])} to {m.get('history_last',m['last'])}.",
        f"**Starting capital in each hypothetical simulation:** ${m.get('starting_capital',1100):,.0f}. **Additional contributions:** ${m.get('contribution',250):,.0f} every {m.get('contribution_every_sessions',10)} trading sessions.",
        f"**Source:** {m['source']}. Historical results, not future forecasts.","",
        "## Portfolio strategy results","",
        "| Portfolio | Strategy | Ending value | Deposits | Net profit before tax | TWR | Maximum drawdown | Volatility | Trades |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|"]
    for _,r in s[s.portfolio.isin(["Tech1","Tech2","Tech3","Core"])].iterrows():
        lines.append(f"| {r.portfolio} | {r.strategy} | {fmt(r.ending_value,'dollar')} | {fmt(r.contributed,'dollar')} | {fmt(r.profit,'dollar')} | {fmt(r.time_weighted_return)} | {fmt(r.max_drawdown)} | {fmt(r.volatility)} | {int(r.trades)} |")
    lines+=["","## Individual asset history","",
            "| Ticker | 1Y historical median | 2Y historical median | Volatility | Max drawdown | Frequency of 10% dip within 3M | Median completed recovery (sessions) |",
            "|---|---:|---:|---:|---:|---:|---:|"]
    for _,r in a.iterrows():
        lines.append(f"| {r.ticker} | {fmt(r['1y_historical_median'])} | {fmt(r['2y_historical_median'])} | {fmt(r.volatility)} | {fmt(r.max_drawdown)} | {fmt(r['3m_dip_10_historical_frequency'])} | {r.median_peak_recovery_sessions if pd.notna(r.median_peak_recovery_sessions) else 'unavailable'} |")
    lines+=["","## Interpretation notes","",
       "- **Each experiment is separate.** The account starts with $1,100, but total deposits also include recurring $250 contributions; do not confuse total deposits with the starting investment.",
       "- **TWR** measures invested strategy growth largely independently of deposits; **net profit** is ending value minus total deposits and is not the same as TWR.",
       "- Recovery durations exclude ongoing drawdowns. Check unresolved dips in asset_metrics.csv.",
       "- Repeating overlapping historical windows does **not** establish reliable probabilities for future dips.",
       "- No taxes, interest on idle cash, commissions, bid-ask spreads, live forecasting, or macroeconomic adjustments are modeled.",
       "- A 2-3-year investment deadline means even a high long-run median return could coexist with a large loss at withdrawal.",
       "- Compare A/B/C within each portfolio, and compare added-stock portfolios with Core under the same strategy.",
       "- **Do not treat the largest backtested winner as an approved investment.** Forward testing and valuation checks are still required."]
    (root/"REPORT.md").write_text("\n".join(lines)+"\n")
    print("Wrote",root/"REPORT.md")
if __name__=="__main__":main()

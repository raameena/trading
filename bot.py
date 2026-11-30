"""Paper-only technology portfolio backtester; does not place orders."""
import argparse, json
from pathlib import Path
import numpy as np
import pandas as pd

HORIZONS={"1m":21,"3m":63,"6m":126,"1y":252,"2y":504}

def prices_load(config,csv=None):
    tickers=sorted(set().union(*[set(p) for p in config["portfolios"].values()]))
    if csv:
        data=pd.read_csv(csv,index_col=0,parse_dates=True)
    else:
        import yfinance as yf
        raw=yf.download(tickers,start=config["start"],auto_adjust=True,progress=False,threads=False)
        if raw.empty: raise ValueError("No Yahoo Finance prices received; supply --csv.")
        data=raw["Close"]
    data.index=pd.to_datetime(data.index).tz_localize(None)
    data=data.sort_index().loc[config["start"]:].reindex(columns=tickers).dropna()
    if len(data)<505 or data.index.has_duplicates or not np.isfinite(data.to_numpy()).all() or (data<=0).any().any():
        raise ValueError("Need >=505 complete daily adjusted-close observations for all tickers.")
    return data

def asset_metrics(prices):
    rows=[]
    for ticker,s in prices.items():
        r=s.pct_change().dropna();dd=s/s.cummax()-1
        row=dict(ticker=ticker,volatility=r.std()*np.sqrt(252),max_drawdown=dd.min(),current_drawdown=dd.iloc[-1])
        a=s.to_numpy(dtype=float)
        for threshold in (.05,.10,.20):
            window_min=[np.min(v/np.maximum.accumulate(v)-1) for v in (a[i:i+64] for i in range(len(a)-63))]
            row["3m_dip_"+str(int(threshold*100))+"_historical_frequency"]=np.mean(np.array(window_min)<=-threshold)
        for label,n in HORIZONS.items():
            v=s.pct_change(n).dropna()
            row.update({label+"_historical_mean":v.mean(),label+"_historical_median":v.median(),label+"_p10":v.quantile(.10),label+"_p90":v.quantile(.90),label+"_loss_frequency":(v<0).mean(),label+"_hit20_frequency":(v>=.20).mean(),label+"_hit40_frequency":(v>=.40).mean()})
        peak=a[0];peak_i=0;episodes=[];outstanding=False
        for i,v in enumerate(a[1:],1):
            if v>=peak:
                if outstanding:episodes.append(i-peak_i)
                peak=v;peak_i=i;outstanding=False
            elif v/peak-1<=-.1:outstanding=True
        row["recovered_10pct_episodes"]=len(episodes)
        row["unrecovered_10pct_episodes"]=int(outstanding)
        row["median_peak_recovery_sessions"]=np.median(episodes) if episodes else np.nan
        rows.append(row)
    return pd.DataFrame(rows)

def simulate(prices,weights,mode,config):
    p=prices[list(weights)]
    w=np.array(list(weights.values()),dtype=float)
    if not np.isclose(w.sum(),1):raise ValueError("Weights must sum to one")
    fee=config["trading_fee_bps"]/10000
    units=np.zeros(len(w)); cash=np.zeros(len(w))
    peak=p.iloc[0].to_numpy(dtype=float).copy(); bottom=peak.copy()
    exited=np.zeros(len(w),dtype=bool); pending=np.ones(len(w),dtype=int)
    nav=[];flows=[];trades=[]
    for i,(date,row) in enumerate(p.iterrows()):
        px=row.to_numpy(dtype=float)
        deposit=config["initial_cash"] if i==0 else config["contribution"] if i%config["contribution_every_sessions"]==0 else 0
        cash+=w*deposit
        for j,t in enumerate(p.columns):
            if pending[j]==-1 and units[j]>0:
                gross=units[j]*px[j];cash[j]+=gross*(1-fee);units[j]=0
                exited[j]=True;bottom[j]=px[j]
                trades.append((date,t,"SELL",gross,gross*fee))
            elif pending[j]==1 and cash[j]>0:
                gross=cash[j];units[j]+=gross*(1-fee)/px[j];cash[j]=0
                if exited[j]:peak[j]=px[j]
                exited[j]=False
                trades.append((date,t,"BUY",gross,gross*fee))
        nav.append(float(np.sum(cash+units*px)));flows.append(deposit)
        peak=np.where(exited,peak,np.maximum(peak,px))
        bottom=np.where(exited,np.minimum(bottom,px),px)
        drawdown=px/peak-1
        next_deposit=(i+1)%config["contribution_every_sessions"]==0
        if mode=="A":pending=np.where((drawdown<=-config["dip_threshold"])&(cash>0),1,0)
        elif mode=="B":pending=np.full(len(w),int(next_deposit))
        elif mode=="C":
            pending=np.where(exited,(px/bottom-1>=config["reentry_rebound"]).astype(int),np.where(drawdown<=-config["exit_drawdown"],-1,int(next_deposit)))
        else:raise ValueError("Unknown strategy")
    daily=pd.DataFrame({"value":nav,"contribution":flows},index=p.index)
    daily["daily_twr"]=(daily.value-daily.contribution)/daily.value.shift()-1
    daily["growth_index"]=(1+daily.daily_twr.fillna(0)).cumprod()
    trades=pd.DataFrame(trades,columns=["date","ticker","side","gross","fee"])
    invested=sum(flows)
    r=daily.daily_twr.dropna()
    summary=dict(ending_value=nav[-1],contributed=invested,profit=nav[-1]-invested,
        profit_over_contributions=nav[-1]/invested-1,time_weighted_return=daily.growth_index.iloc[-1]-1,
        max_drawdown=(daily.growth_index/daily.growth_index.cummax()-1).min(),
        volatility=r.std()*np.sqrt(252),trades=len(trades),cash_remaining=cash.sum())
    return daily,trades,summary

def main():
    a=argparse.ArgumentParser();a.add_argument("--config",default="config.json");a.add_argument("--csv");a.add_argument("--out",default="reports")
    args=a.parse_args();config=json.loads(Path(args.config).read_text())
    prices=prices_load(config,args.csv);out=Path(args.out);out.mkdir(parents=True,exist_ok=True)
    sessions=int(config.get("backtest_sessions",504))
    if sessions<2 or sessions>len(prices):raise ValueError("Invalid backtest_sessions; must be between 2 and available price observations.")
    backtest_prices=prices.tail(sessions)
    asset_metrics(prices).to_csv(out/"asset_metrics.csv",index=False)
    prices.pct_change().corr().to_csv(out/"correlation.csv")
    summary=[];daily_rows=[];trade_rows=[]
    for name,weights in config["portfolios"].items():
        for mode in "ABC":
            d,t,s=simulate(backtest_prices,weights,mode,config)
            label=name+"_"+mode;summary.append(dict(portfolio=name,strategy=mode,bot=label,**s))
            daily_rows.append(d.assign(bot=label).reset_index(names="date"))
            trade_rows.append(t.assign(bot=label))
    for ticker in prices.columns:
        for mode in "ABC":
            _,_,s=simulate(backtest_prices,{ticker:1.},mode,config)
            summary.append(dict(portfolio=ticker,strategy=mode,bot=ticker+"_"+mode,**s))
    result=pd.DataFrame(summary)
    result.to_csv(out/"portfolio_summary.csv",index=False)
    result[result.portfolio.isin(prices.columns)].to_csv(out/"strategy_comparison.csv",index=False)
    pd.concat(daily_rows,ignore_index=True).to_csv(out/"portfolio_daily_values.csv",index=False)
    pd.concat(trade_rows,ignore_index=True).to_csv(out/"portfolio_trades.csv",index=False)
    (out/"run_metadata.json").write_text(json.dumps(dict(source="User CSV" if args.csv else "Yahoo Finance",first=str(backtest_prices.index[0].date()),last=str(backtest_prices.index[-1].date()),observations=len(backtest_prices),history_first=str(prices.index[0].date()),history_last=str(prices.index[-1].date()),history_observations=len(prices),starting_capital=config["initial_cash"],contribution=config["contribution"],contribution_every_sessions=config["contribution_every_sessions"]),indent=2))
    print(result[result.portfolio.isin(config["portfolios"])].round(4).to_string(index=False))
    print("Detailed CSV reports in",out)

if __name__=="__main__": main()

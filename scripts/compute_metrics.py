import pandas as pd, numpy as np, os
import matplotlib.pyplot as plt
os.makedirs("reports/charts", exist_ok=True)

nav=pd.read_csv("data/processed/nav_history_clean.csv",parse_dates=["date"])
master=pd.read_csv("data/processed/01_fund_master_clean.csv")
perf=pd.read_csv("data/processed/scheme_performance_clean.csv")
bench=pd.read_csv("data/processed/10_benchmark_indices_clean.csv",parse_dates=["date"])

bmap={"NIFTY 50 TRI":"NIFTY50","NIFTY 100 TRI":"NIFTY100","NIFTY Midcap 150 TRI":"NIFTY_MIDCAP150",
"NIFTY Midcap 50 TRI":"NIFTY_MIDCAP150","NIFTY 500 TRI":"NIFTY500","BSE 250 SmallCap TRI":"BSE_SMALLCAP",
"CRISIL Liquid Fund AI Index":"CRISIL_LIQUID","CRISIL Dynamic Gilt Index":"CRISIL_GILT",
"CRISIL Short Term Bond Index":"CRISIL_LIQUID"}
master["bench_code"]=master["benchmark"].map(bmap)

nav=nav.sort_values(["amfi_code","date"])
nav["daily_return"]=nav.groupby("amfi_code")["nav"].pct_change()
bench=bench.sort_values(["index_name","date"])
bench["bench_return"]=bench.groupby("index_name")["close_value"].pct_change()
nav.to_csv("data/processed/nav_daily_returns.csv",index=False)

rf=0.065; rows=[]
for code,g in nav.groupby("amfi_code"):
    g=g.dropna(subset=["daily_return"]); m=master[master.amfi_code==code]
    if m.empty or len(g)<100: continue
    m=m.iloc[0]; r=g["daily_return"]; years=(g.date.max()-g.date.min()).days/365.25
    cagr=(g.nav.iloc[-1]/g.nav.iloc[0])**(1/years)-1
    def trail(y):
        old=g[g.date<=g.date.max()-pd.DateOffset(years=y)]
        return (g.nav.iloc[-1]/old.nav.iloc[-1])**(1/y)-1 if len(old) else np.nan
    vol=r.std()*np.sqrt(252)
    sharpe=(cagr-rf)/vol if vol else np.nan
    downside=r[r<0].std()*np.sqrt(252)
    sortino=(cagr-rf)/downside if downside else np.nan
    dd=g.nav/g.nav.cummax()-1
    b=bench[bench.index_name==m.bench_code][["date","bench_return"]]
    j=g.merge(b,on="date").dropna()
    beta=np.cov(j.daily_return,j.bench_return)[0,1]/np.var(j.bench_return) if len(j)>50 else np.nan
    alpha=(j.daily_return.mean()-beta*j.bench_return.mean())*252 if len(j)>50 else np.nan
    exp=perf.loc[perf.amfi_code==code,"expense_ratio_pct"]
    rows.append(dict(amfi_code=code,scheme_name=m.scheme_name,fund_house=m.fund_house,category=m.category,
    sub_category=m.sub_category,benchmark=m.benchmark,return_1yr_pct=trail(1)*100,return_3yr_pct=trail(3)*100,
    cagr_pct=cagr*100,volatility_pct=vol*100,sharpe=sharpe,sortino=sortino,alpha_pct=alpha*100,beta=beta,
    max_drawdown_pct=dd.min()*100,expense_ratio_pct=exp.iloc[0] if len(exp) else np.nan))
df=pd.DataFrame(rows)

def pct(s,asc=True): return s.rank(pct=True,ascending=asc)*100
df["score"]=0.30*pct(df.return_3yr_pct)+0.25*pct(df.sharpe)+0.20*pct(df.alpha_pct)+0.15*pct(df.expense_ratio_pct,False)+0.10*pct(df.max_drawdown_pct)
df=df.sort_values("score",ascending=False); df["rank"]=range(1,len(df)+1)
df.to_csv("data/processed/fund_scorecard.csv",index=False)
df[["amfi_code","scheme_name","benchmark","alpha_pct","beta"]].to_csv("data/processed/alpha_beta.csv",index=False)
print(df[["rank","scheme_name","return_3yr_pct","sharpe","alpha_pct","max_drawdown_pct","score"]].head(15).to_string())

top=df.head(5)
plt.figure(figsize=(10,6)); plt.barh(df.head(10).scheme_name.str[:35],df.head(10).sharpe); plt.title("Top 10 Funds by Sharpe Ratio"); plt.tight_layout(); plt.savefig("reports/charts/top10_sharpe.png"); plt.close()

plt.figure(figsize=(10,6)); plt.scatter(df.volatility_pct,df.return_3yr_pct); plt.xlabel("Volatility %"); plt.ylabel("3Y CAGR %"); plt.title("Risk vs Return"); plt.grid(True); plt.tight_layout(); plt.savefig("reports/charts/risk_return.png"); plt.close()

plt.figure(figsize=(12,6))
for _,x in top.iterrows():
    g=nav[nav.amfi_code==x.amfi_code]; plt.plot(g.date,g.nav/g.nav.iloc[0]*100,label=x.scheme_name[:30])
b=bench[bench.index_name=="NIFTY100"]; plt.plot(b.date,b.close_value/b.close_value.iloc[0]*100,"k--",label="NIFTY100")
plt.legend(fontsize=7); plt.title("Growth of Rs.100 - Top 5 vs Benchmark"); plt.tight_layout(); plt.savefig("reports/charts/nav_growth_top5.png"); plt.close()

plt.figure(figsize=(12,6))
for _,x in top.iterrows():
    g=nav[nav.amfi_code==x.amfi_code].copy(); g["roll"]=g.nav.pct_change(90)*100; plt.plot(g.date,g.roll,label=x.scheme_name[:30])
plt.legend(fontsize=7); plt.title("Rolling 90-Day Return % - Top 5"); plt.tight_layout(); plt.savefig("reports/charts/rolling_90d.png"); plt.close()

with open("reports/performance_findings.md","w") as f:
    f.write("# Fund Performance Findings\n\n")
    f.write(f"Top ranked fund: {df.iloc[0].scheme_name} (Score {df.iloc[0].score:.1f}, 3Y CAGR {df.iloc[0].return_3yr_pct:.2f}%, Sharpe {df.iloc[0].sharpe:.2f})\n\n")
    f.write(df.head(10)[["rank","scheme_name","return_3yr_pct","sharpe","sortino","alpha_pct","beta","max_drawdown_pct","score"]].to_string(index=False))
print("DONE: fund_scorecard.csv, alpha_beta.csv, 4 charts, performance_findings.md")
import pandas as pd, numpy as np, os
import matplotlib.pyplot as plt
os.makedirs("reports/charts", exist_ok=True)
nav=pd.read_csv("data/processed/nav_history_clean.csv",parse_dates=["date"]).sort_values(["amfi_code","date"])
nav["ret"]=nav.groupby("amfi_code")["nav"].pct_change()
rows=[]
for code,g in nav.groupby("amfi_code"):
    r=g["ret"].dropna(); cum=(1+r).cumprod(); dd=cum/cum.cummax()-1
    ann_ret=r.mean()*252; ann_vol=r.std()*np.sqrt(252)
    rows.append({"amfi_code":code,"ann_return_pct":ann_ret*100,"ann_volatility_pct":ann_vol*100,
    "sharpe":(ann_ret-0.06)/ann_vol if ann_vol else np.nan,
    "sortino":(ann_ret-0.06)/(r[r<0].std()*np.sqrt(252)) if r[r<0].std() else np.nan,
    "var_95_pct":np.percentile(r,5)*100,"cvar_95_pct":r[r<=np.percentile(r,5)].mean()*100,
    "max_drawdown_pct":dd.min()*100})
df=pd.DataFrame(rows)
try:
    fm=pd.read_csv("data/processed/01_fund_master_clean.csv")
    name=[c for c in fm.columns if "scheme" in c or "fund_name" in c][0]
    df=df.merge(fm[["amfi_code",name]],on="amfi_code",how="left")
except Exception as e: print("Name merge skipped",e)
df=df.sort_values("sharpe",ascending=False)
df.to_csv("reports/advanced_risk_metrics.csv",index=False)
plt.figure(figsize=(10,6)); plt.scatter(df.ann_volatility_pct,df.ann_return_pct); plt.xlabel("Volatility %"); plt.ylabel("Return %"); plt.title("Risk vs Return"); plt.tight_layout(); plt.savefig("reports/charts/risk_return.png"); plt.close()
with open("reports/advanced_findings.md","w") as f: f.write("# Advanced Analytics\n\n"+df.head(10).to_string(index=False))
print(df.head(10).to_string()); print("Saved reports/advanced_risk_metrics.csv")

import pandas as pd, glob, os, shutil
os.makedirs("dashboard/data", exist_ok=True)
mapping={
 "fund_master":"fund_master.csv",
 "nav_history":"nav_history.csv",
 "aum_by_fund_house":"aum_fund_house.csv",
 "monthly_sip":"sip_inflows.csv",
 "category_inflows":"category_inflows.csv",
 "industry_folio":"folio_count.csv",
 "scheme_performance":"scheme_performance.csv",
 "investor_transactions":"transactions.csv",
 "portfolio_holdings":"holdings.csv",
 "benchmark":"benchmark.csv",
}
for key,out in mapping.items():
    files=[f for f in glob.glob("data/processed/*_clean.csv") if key in f]
    if not files:
        print("MISSING",key); continue
    df=pd.read_csv(files[0])
    if out=="transactions.csv":
        df["transaction_date"]=pd.to_datetime(df["transaction_date"])
        df["year"]=df["transaction_date"].dt.year
        df["month"]=df["transaction_date"].dt.strftime("%Y-%m")
    if out=="nav_history.csv":
        df["date"]=pd.to_datetime(df["date"])
        df["year"]=df["date"].dt.year
    df.to_csv(f"dashboard/data/{out}",index=False)
    print(out,df.shape)
print("Done")
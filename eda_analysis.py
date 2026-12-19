import pandas as pd
import matplotlib.pyplot as plt
import os
os.makedirs("reports/charts", exist_ok=True)

fund = pd.read_csv("data/processed/01_fund_master_clean.csv")
nav = pd.read_csv("data/processed/nav_history_clean.csv", parse_dates=["date"])
sip = pd.read_csv("data/processed/04_monthly_sip_inflows_clean.csv")
perf = pd.read_csv("data/processed/scheme_performance_clean.csv")
tx = pd.read_csv("data/processed/investor_transactions_clean.csv")

print("Funds by category:\n", fund["category"].value_counts())
print("\nFunds by fund house:\n", fund["fund_house"].value_counts())
print("\nTop 5 schemes by 3yr return:\n", perf.nlargest(5, "return_3yr_pct")[["scheme_name","return_3yr_pct"]].to_string(index=False))
print("\nTransactions by state top 5:\n", tx["state"].value_counts().head())
print("\nAvg SIP amount:", round(tx[tx.transaction_type=="Sip"]["amount_inr"].mean(),2))

# Chart 1: NAV trend for 1 scheme
one = nav[nav.amfi_code==nav.amfi_code.iloc[0]]
plt.figure(figsize=(10,5)); plt.plot(one["date"], one["nav"]); plt.title("NAV Trend - First Scheme"); plt.xlabel("Date"); plt.ylabel("NAV"); plt.tight_layout(); plt.savefig("reports/charts/nav_trend.png"); plt.close()

# Chart 2: Funds by category
fund["category"].value_counts().plot(kind="bar", figsize=(10,5), title="Funds by Category"); plt.tight_layout(); plt.savefig("reports/charts/funds_by_category.png"); plt.close()

# Chart 3: SIP inflows
print("\nSIP columns:", list(sip.columns))
print(sip.head().to_string())

print("\nCharts saved in reports/charts")
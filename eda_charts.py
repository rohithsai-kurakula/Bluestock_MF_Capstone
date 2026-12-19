import pandas as pd
import matplotlib.pyplot as plt
import os
os.makedirs("reports/charts", exist_ok=True)

sip = pd.read_csv("data/processed/04_monthly_sip_inflows_clean.csv", parse_dates=["month"])
aum = pd.read_csv("data/processed/03_aum_by_fund_house_clean.csv")
tx = pd.read_csv("data/processed/investor_transactions_clean.csv")
perf = pd.read_csv("data/processed/scheme_performance_clean.csv")

print("AUM columns:", list(aum.columns))
print(aum.head().to_string())
print("\nLatest SIP inflow:", sip.iloc[-1]["month"], sip.iloc[-1]["sip_inflow_crore"], "crore")
print("SIP growth first to last %:", round((sip.iloc[-1]["sip_inflow_crore"]/sip.iloc[0]["sip_inflow_crore"]-1)*100,1))

plt.figure(figsize=(10,5)); plt.plot(sip["month"], sip["sip_inflow_crore"], marker="o"); plt.title("Monthly SIP Inflows (Crore)"); plt.tight_layout(); plt.savefig("reports/charts/sip_trend.png"); plt.close()

tx["state"].value_counts().head(10).plot(kind="barh", figsize=(10,5), title="Top 10 States by Transactions"); plt.tight_layout(); plt.savefig("reports/charts/top_states.png"); plt.close()

tx["transaction_type"].value_counts().plot(kind="pie", autopct="%1.1f%%", figsize=(7,7), title="Transaction Type Share"); plt.ylabel(""); plt.tight_layout(); plt.savefig("reports/charts/transaction_share.png"); plt.close()

plt.figure(figsize=(8,5)); plt.scatter(perf["expense_ratio_pct"] if "expense_ratio_pct" in perf else perf.iloc[:,5], perf["return_3yr_pct"]); plt.xlabel("Expense / Risk metric"); plt.ylabel("3yr Return %"); plt.title("Expense vs 3yr Return"); plt.tight_layout(); plt.savefig("reports/charts/expense_vs_return.png"); plt.close()

print("4 more charts saved. Total 6 charts")

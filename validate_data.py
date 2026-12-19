import pandas as pd
fund = pd.read_csv("data/processed/01_fund_master_clean.csv")
nav = pd.read_csv("data/processed/nav_history_clean.csv")
tx = pd.read_csv("data/processed/investor_transactions_clean.csv")
perf = pd.read_csv("data/processed/scheme_performance_clean.csv")

print("Fund master codes:", fund["amfi_code"].nunique())
print("NAV codes:", nav["amfi_code"].nunique())
print("Codes in NAV not in fund master:", set(nav["amfi_code"]) - set(fund["amfi_code"]))
print("Codes in transactions not in fund master:", set(tx["amfi_code"]) - set(fund["amfi_code"]))
print("Codes in performance not in fund master:", set(perf["amfi_code"]) - set(fund["amfi_code"]))
print("\nExpense ratio range:", fund["expense_ratio_pct"].min(), "to", fund["expense_ratio_pct"].max())
print("Risk categories:", fund["risk_category"].unique())

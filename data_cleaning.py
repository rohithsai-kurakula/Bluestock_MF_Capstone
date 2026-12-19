import pandas as pd
import os
os.makedirs("data/processed", exist_ok=True)

# 1 NAV history
nav = pd.read_csv("data/raw/02_nav_history.csv")
nav["date"] = pd.to_datetime(nav["date"])
nav = nav.sort_values(["amfi_code", "date"]).drop_duplicates()
nav = nav[nav["nav"] > 0]
nav.to_csv("data/processed/nav_history_clean.csv", index=False)
print("NAV clean:", nav.shape, nav["date"].min(), "to", nav["date"].max())

# 2 Investor transactions
tx = pd.read_csv("data/raw/08_investor_transactions.csv")
tx["transaction_date"] = pd.to_datetime(tx["transaction_date"])
tx["transaction_type"] = tx["transaction_type"].str.strip().str.title()
tx = tx[(tx["amount_inr"] > 0)].drop_duplicates()
tx.to_csv("data/processed/investor_transactions_clean.csv", index=False)
print("Transactions clean:", tx.shape)
print(tx["transaction_type"].value_counts().to_dict())

# 3 Scheme performance
perf = pd.read_csv("data/raw/07_scheme_performance.csv")
for c in perf.columns:
    if "return" in c or "ratio" in c or "alpha" in c or "beta" in c or "std" in c or "drawdown" in c:
        perf[c] = pd.to_numeric(perf[c], errors="coerce")
perf.to_csv("data/processed/scheme_performance_clean.csv", index=False)
print("Performance clean:", perf.shape)

# 4 Copy remaining files after date fix where possible
for f in os.listdir("data/raw"):
    if f.endswith(".csv") and f not in ["02_nav_history.csv","08_investor_transactions.csv","07_scheme_performance.csv"]:
        df = pd.read_csv(f"data/raw/{f}").drop_duplicates()
        for c in df.columns:
            if "date" in c or "month" in c:
                df[c] = pd.to_datetime(df[c], errors="coerce")
        df.to_csv(f"data/processed/{f.replace('.csv','_clean.csv')}", index=False)
        print(f, "->", df.shape)

print("All cleaned files saved to data/processed")

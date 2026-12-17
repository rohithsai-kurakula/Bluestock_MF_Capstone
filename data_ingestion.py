import pandas as pd
import os

raw_path = "data/raw"
files = sorted([f for f in os.listdir(raw_path) if f.endswith(".csv")])
print(f"Total CSV files found: {len(files)}")

for file in files:
    df = pd.read_csv(os.path.join(raw_path, file))
    print("\n" + "="*60)
    print(file)
    print("Shape:", df.shape)
    print("Columns:", list(df.columns))
    print(df.head(2))

# Fund master exploration
print("\n\n--- FUND MASTER EXPLORATION ---")
fund = pd.read_csv("data/raw/01_fund_master.csv")
print(fund.head())
for col in fund.columns:
    if fund[col].nunique() < 50:
        print(f"\nUnique {col}:")
        print(fund[col].unique())
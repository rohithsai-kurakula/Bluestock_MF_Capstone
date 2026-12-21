import pandas as pd
b=pd.read_csv("data/processed/10_benchmark_indices_clean.csv")
m=pd.read_csv("data/processed/01_fund_master_clean.csv")
n=pd.read_csv("data/processed/nav_history_clean.csv")
print(b['index_name'].unique())
print(m[['scheme_name','category','benchmark']].to_string())
print(n['date'].min(), n['date'].max(), n['amfi_code'].nunique())
print(b['date'].min(), b['date'].max())

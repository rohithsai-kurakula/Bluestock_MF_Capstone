import pandas as pd, glob
for f in sorted(glob.glob("data/processed/*_clean.csv")):
    df=pd.read_csv(f)
    print("\n",f,df.shape)
    print(list(df.columns))
    print(df.head(2).to_string())
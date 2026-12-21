import sqlite3
import pandas as pd
from pathlib import Path

processed = Path("data/processed")
db_path = Path("db/mutual_funds.db")
conn = sqlite3.connect(db_path)

for file in processed.glob("*_clean.csv"):
    table_name = file.stem.replace("_clean", "")
    if table_name[:2].isdigit():
        table_name = table_name[3:]
    df = pd.read_csv(file)
    df.to_sql(table_name, conn, if_exists="replace", index=False)
    print(table_name, df.shape)

conn.close()
print("Done:", db_path)
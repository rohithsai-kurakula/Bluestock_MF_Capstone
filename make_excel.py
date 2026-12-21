import pandas as pd, glob, os
with pd.ExcelWriter("dashboard/dashboard_data.xlsx", engine="openpyxl") as writer:
    for f in sorted(glob.glob("dashboard/data/*.csv")):
        name=os.path.basename(f).replace(".csv","")[:31]
        pd.read_csv(f).to_excel(writer, sheet_name=name, index=False)
        print(name)
print("Done")

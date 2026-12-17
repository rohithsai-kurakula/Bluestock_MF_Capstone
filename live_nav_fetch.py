import requests
import pandas as pd
import os

schemes = {
    125497: "HDFC_Top_100",
    119551: "SBI_Bluechip",
    120503: "ICICI_Bluechip",
    118632: "Nippon_Large_Cap",
    120465: "Axis_Bluechip",
    120841: "Kotak_Bluechip"
}

os.makedirs("data/raw/live_nav", exist_ok=True)

for code, name in schemes.items():
    url = f"https://api.mfapi.in/mf/{code}"
    response = requests.get(url)
    data = response.json()
    
    df = pd.DataFrame(data["data"])
    df["amfi_code"] = code
    df["scheme_name"] = data["meta"]["scheme_name"]
    
    file_path = f"data/raw/live_nav/{name}.csv"
    df.to_csv(file_path, index=False)
    print(name, "saved, rows:", len(df), "latest NAV:", df.iloc[0]["nav"], "date:", df.iloc[0]["date"])

print("All live NAV fetched")
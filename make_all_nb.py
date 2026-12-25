import json, os
def make(title, files, out):
    cells=[{"cell_type":"markdown","metadata":{},"source":title}]
    for f in files:
        if os.path.exists(f):
            cells.append({"cell_type":"markdown","metadata":{},"source":"## "+f})
            cells.append({"cell_type":"code","metadata":{},"execution_count":None,"outputs":[],"source":open(f,encoding="utf-8",errors="ignore").read()})
    nb={"cells":cells,"metadata":{"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python"}},"nbformat":4,"nbformat_minor":5}
    json.dump(nb,open(out,"w",encoding="utf-8"),indent=1)
    print(out)
make("# 01 - Data Ingestion and Cleaning",["data_ingestion.py","live_nav_fetch.py","data_cleaning.py","validate_data.py"],"notebooks/01_data_ingestion.ipynb")
make("# 02 - Exploratory Data Analysis",["eda_analysis.py","eda_charts.py"],"notebooks/02_eda.ipynb")
make("# 04 - Advanced Analytics",["advanced_analytics.py"],"notebooks/04_advanced_analytics.ipynb")
make("# 05 - SQL and Dashboard Preparation",["sql/load_to_sqlite.py","sql/run_queries.py","prepare_dashboard.py"],"notebooks/05_sql_dashboard.ipynb")
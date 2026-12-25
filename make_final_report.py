import os
def read(p): return open(p,encoding="utf-8").read() if os.path.exists(p) else "Not available"
charts="\n".join("- charts/"+f for f in sorted(os.listdir("reports/charts")))
report=f"""# Bluestock Mutual Fund Capstone - Final Report

## 1. Objective
Analyse mutual fund performance, investor behaviour, SIP trends and risk metrics to support data-driven investment decisions.

## 2. Data & Methodology
- Cleaned fund master, NAV history, transactions and holdings data
- Loaded data into SQLite and ran SQL queries
- Python (Pandas, NumPy, Matplotlib) for EDA and performance analytics
- Power BI dashboard for KPI visualisation

## 3. Fund Performance
{read("reports/performance_findings.md")}

## 4. Exploratory Data Analysis
{read("reports/eda_findings.md")}

## 5. Advanced Analytics & Risk Metrics
{read("reports/advanced_findings.md")}

## 6. Charts Generated
{charts}

## 7. Conclusion
Punjab leads in SIP amount with average SIP around Rs 11,018. Risk-adjusted metrics (Sharpe, Sortino, VaR, Max Drawdown) help compare funds beyond returns alone. Consistent SIP investors show better long-term wealth creation.

## 8. Deliverables
- Cleaned datasets and SQLite database
- SQL queries, EDA charts, performance and risk metrics
-  Power BI dashboard (dashboard/dashboard_data.xlsx)
- This final report
"""
open("reports/Final_Report.md","w",encoding="utf-8").write(report)
print("Final Report created: reports/Final_Report.md")
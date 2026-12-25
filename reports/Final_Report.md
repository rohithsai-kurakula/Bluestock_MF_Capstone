# Bluestock Mutual Fund Capstone - Final Report

## 1. Objective
Analyse mutual fund performance, investor behaviour, SIP trends and risk metrics to support data-driven investment decisions.

## 2. Data & Methodology
- Cleaned fund master, NAV history, transactions and holdings data
- Loaded data into SQLite and ran SQL queries
- Python (Pandas, NumPy, Matplotlib) for EDA and performance analytics
- Power BI dashboard for KPI visualisation

## 3. Fund Performance
# Fund Performance Findings

Top ranked fund: Mirae Asset Large Cap Fund - Regular - Growth (Score 86.7, 3Y CAGR 34.00%, Sharpe 1.69)

 rank                                        scheme_name  return_3yr_pct   sharpe  sortino  alpha_pct      beta  max_drawdown_pct     score
    1      Mirae Asset Large Cap Fund - Regular - Growth       34.000916 1.685770 2.776822  26.983688  0.023704        -11.265729 86.685897
    2             Kotak Flexicap Fund - Regular - Growth       29.582770 1.504037 2.721287  27.794752 -0.024967        -12.973968 82.461538
    3           ICICI Pru Midcap Fund - Regular - Growth       31.777537 1.397525 2.403245  29.309932 -0.001581        -18.188514 81.599359
    4          ICICI Pru Bluechip Fund - Direct - Growth       32.487429 1.192935 2.097952  21.194784  0.016246        -12.588276 79.846154
    5 HDFC Mid-Cap Opportunities Fund - Regular - Growth       32.442459 1.269610 2.123333  26.333933  0.031053        -16.217209 78.522436
    6                Axis Midcap Fund - Regular - Growth       35.111802 1.125330 1.920731  26.931147 -0.037469        -20.960884 77.298077
    7          SBI Bluechip Fund - Regular Plan - Growth       30.456524 1.407624 2.493400  23.201092 -0.031779        -15.012385 74.072115
    8      Mirae Asset Tax Saver Fund - Regular - Growth       29.178902 1.427075 2.480956  27.507714  0.038228        -16.396743 72.511218
    9      ABSL Frontline Equity Fund - Regular - Growth       28.967695 1.168451 2.046996  21.399728  0.021105        -11.291596 66.796474
   10         SBI Small Cap Fund - Regular Plan - Growth       26.669922 1.049881 1.860644  31.512171 -0.047592        -28.706006 66.750000

## 4. Exploratory Data Analysis
# Day 3 EDA Findings

## Key Insights
1. 40 schemes across Equity, Debt, Hybrid categories from 10 fund houses.
2. Monthly SIP inflows grew 169.2%, reaching Rs 31,002 crore in Dec 2025.
3. Average SIP transaction amount is Rs 11,018.
4. SIP is the dominant transaction type, followed by Lumpsum and Redemption.
5. SBI Mutual Fund has the highest AUM among fund houses.
6. NAV shows long-term upward trend with short-term volatility.

## Charts Created
- nav_trend.png
- funds_by_category.png
- sip_trend.png
- top_states.png
- transaction_share.png
- expense_vs_return.png


## 5. Advanced Analytics & Risk Metrics
# Advanced Analytics

 amfi_code  ann_return_pct  ann_volatility_pct   sharpe  sortino  var_95_pct  cvar_95_pct  max_drawdown_pct
    120507        6.744844            0.493913 1.508048 3.200683   -0.022157    -0.037258         -0.097731
    148567       27.056620           14.193707 1.483518 2.443671   -1.355978    -1.762288        -11.265729
    120843       27.260224           15.886987 1.338216 2.421264   -1.450794    -1.838108        -12.973968
    148569       28.326162           17.674007 1.263220 2.196096   -1.711819    -2.132831        -16.396743
    119551       23.103315           13.741434 1.244653 2.204720   -1.284623    -1.639681        -15.012385
    120505       29.265272           19.290949 1.206020 2.073924   -1.889179    -2.434207        -18.188514
    149323       26.590815           17.746159 1.160297 1.921767   -1.788208    -2.260664        -17.248106
    100033       27.211057           18.936711 1.120102 1.873292   -1.903354    -2.345576        -16.217209
    118632       21.803695           14.148352 1.116999 1.910580   -1.395405    -1.761858        -17.414075
    101206       21.464662           14.568213 1.061535 1.859690   -1.328166    -1.743943        -11.291596

## 6. Charts Generated
- charts/expense_vs_return.png
- charts/funds_by_category.png
- charts/nav_growth_top5.png
- charts/nav_trend.png
- charts/risk_return.png
- charts/rolling_90d.png
- charts/sip_trend.png
- charts/top10_sharpe.png
- charts/top_states.png
- charts/transaction_share.png

## 7. Conclusion
Punjab leads in SIP amount with average SIP around Rs 11,018. Risk-adjusted metrics (Sharpe, Sortino, VaR, Max Drawdown) help compare funds beyond returns alone. Consistent SIP investors show better long-term wealth creation.

## 8. Deliverables
- Cleaned datasets and SQLite database
- SQL queries, EDA charts, performance and risk metrics
-  Power BI dashboard (dashboard/dashboard_data.xlsx)
- This final report

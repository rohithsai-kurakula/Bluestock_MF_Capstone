import json
cells=[]
def md(t): cells.append({"cell_type":"markdown","metadata":{},"source":t})
def code(t): cells.append({"cell_type":"code","metadata":{},"execution_count":None,"outputs":[],"source":t})

md("# 03 - Fund Performance Analytics\nCAGR, Sharpe, Sortino, Alpha, Beta, Max Drawdown and Fund Scorecard (0-100).\n\nScore = 30% 3Y Return + 25% Sharpe + 20% Alpha + 15% Low Expense + 10% Low Drawdown")
code("import pandas as pd\npd.set_option('display.max_columns',None)\nscore=pd.read_csv('../data/processed/fund_scorecard.csv')\nscore.head(15)")
code("score[['rank','scheme_name','category','return_1yr_pct','return_3yr_pct','cagr_pct','volatility_pct','sharpe','sortino','max_drawdown_pct','score']].round(2)")
code("ab=pd.read_csv('../data/processed/alpha_beta.csv')\nab.sort_values('alpha_pct',ascending=False).round(3)")
md("## Key Findings\n- Top ranked: Mirae Asset Large Cap Fund (Score 86.7, 3Y CAGR 34.0%, Sharpe 1.69)\n- 2nd: Kotak Flexicap Fund (82.5), 3rd: ICICI Pru Midcap Fund (81.6)\n- Small-cap funds gave high returns but deepest drawdowns (up to -31%)\n- Liquid funds: lowest volatility and drawdown, suitable for capital preservation")
code("from IPython.display import Image, display\nfor f in ['top10_sharpe.png','risk_return.png','nav_growth_top5.png','rolling_90d.png']:\n    display(Image('../reports/charts/'+f))")
md("## Methodology\nDaily returns from NAV, CAGR annualised, Sharpe with 6.5% risk-free rate, Sortino using downside deviation, Alpha/Beta from daily regression vs mapped benchmark TRI, Max Drawdown from peak NAV. Full calculation code: `../performance_analytics.py`")

nb={"cells":cells,"metadata":{"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"}},"nbformat":4,"nbformat_minor":5}
json.dump(nb,open("notebooks/03_performance_analytics.ipynb","w"),indent=1)
print("Notebook created")
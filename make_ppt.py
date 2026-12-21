from pptx import Presentation
from pptx.util import Inches
import os
prs=Presentation()
def slide(title,bullets):
    s=prs.slides.add_slide(prs.slide_layouts[1]); s.shapes.title.text=title
    tf=s.placeholders[1].text_frame; tf.text=bullets[0]
    for b in bullets[1:]: tf.add_paragraph().text=b
def img_slide(title,path):
    if not os.path.exists(path): return
    s=prs.slides.add_slide(prs.slide_layouts[5]); s.shapes.title.text=title
    s.shapes.add_picture(path,Inches(0.7),Inches(1.2),width=Inches(8.5))
s=prs.slides.add_slide(prs.slide_layouts[0])
s.shapes.title.text="Bluestock Mutual Fund Capstone"
s.placeholders[1].text="Fund Performance, EDA & Risk Analytics"
slide("Objective",["Analyse fund performance and risk","Study SIP and investor behaviour","Build dashboard for decision making"])
slide("Data & Methodology",["Cleaned NAV, fund master, transactions data","SQLite + SQL queries","Python: Pandas, NumPy, Matplotlib"])
slide("Key EDA Findings",["Punjab leads in total SIP amount","Average SIP approx Rs 11,018","6 EDA charts generated"])
for f in sorted(os.listdir("reports/charts"))[:4]:
    img_slide(f.replace("_"," ").replace(".png","").title(),"reports/charts/"+f)
slide("Advanced Risk Metrics",["Sharpe and Sortino ratio","VaR 95% and CVaR","Maximum Drawdown","Risk vs Return analysis"])
img_slide("Risk vs Return","reports/charts/risk_return.png")
slide("Conclusion",["Returns alone are not enough, risk matters","Consistent SIP helps long-term wealth","Dashboard + Report ready for submission"])
prs.save("reports/Final_Presentation.pptx")
print("PPT created: reports/Final_Presentation.pptx")
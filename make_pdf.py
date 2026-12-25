import textwrap
from matplotlib.backends.backend_pdf import PdfPages
import matplotlib.pyplot as plt
text=open("reports/Final_Report.md",encoding="utf-8").read()
lines=[]
for p in text.splitlines():
    lines+=textwrap.wrap(p.replace("#","").strip(),95) or [""]
with PdfPages("reports/Final_Report.pdf") as pdf:
    for i in range(0,len(lines),48):
        fig=plt.figure(figsize=(8.27,11.69)); plt.axis("off")
        plt.text(0.07,0.95,"\n".join(lines[i:i+48]),va="top",ha="left",fontsize=9,family="monospace")
        pdf.savefig(fig); plt.close()
print("PDF created")
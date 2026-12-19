"""Static README chart from the verified synthetic aggregation (not a Power BI screenshot)."""
from pathlib import Path
import json
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
s=json.loads((ROOT/"data/processed/summary.json").read_text())
m=s["overall"]
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,"axes.labelcolor":"#405869","xtick.color":"#405869","ytick.color":"#405869"})
fig=plt.figure(figsize=(13,8),facecolor="#f0f5f6")
fig.text(.055,.93,"Retail customer retention",fontsize=27,fontweight="bold",color="#182e3d")
fig.text(.055,.89,"SYNTHETIC SNAPSHOT   |   2025-09-21   |   Not actual retailer data",fontsize=12,color="#59717f")
for i,(val,label) in enumerate([(str(m["Customers"]),"Customers"),(f"{100*m['Churn_Rate']:.2f}%","Inactivity (of labelled)"),(f"{100*m['Repeat_Rate']:.2f}%","Repeat purchase rate"),(f"{m['Mean_Membership_Spend_Proxy']:.2f}","Mean membership spend proxy")]):
 x=.055+.235*i;fig.text(x,.80,val,fontsize=27,fontweight="bold",color="#247c84");fig.text(x,.765,label,fontsize=10,color="#59717f")
gs=fig.add_gridspec(2,2,left=.11,right=.94,bottom=.13,top=.69,wspace=.42,hspace=.58)
def bar(ax,labels,vals,title,xlabel,fmt,color,maxv):
 ax.set_facecolor("white")
 for sp in ("top","right","left"):ax.spines[sp].set_visible(False)
 ax.spines["bottom"].set_color("#b8c5cf");ax.tick_params(axis="y",length=0)
 ax.set_title(title,loc="left",fontweight="bold",fontsize=13,pad=10);ax.set_xlabel(xlabel)
 ax.grid(axis="x",alpha=.22);ax.set_axisbelow(True);ax.barh(labels,vals,color=color,height=.55)
 ax.invert_yaxis();ax.set_xlim(0,maxv)
 for i,v in enumerate(vals):ax.text(v+maxv*.018,i,fmt(v),va="center",fontsize=11)
tiers={r["Loyalty_Tier"]:r for r in s["Loyalty_Tier"]}
order=["Basic","Plus","Premium","Elite"]
bar(fig.add_subplot(gs[0,0]),order,[100*tiers[t]["Churn_Rate"] for t in order],"Inactivity by loyalty tier","Share of labelled customers (%)",lambda x:f"{x:.1f}%","#b76d45",47)
ts={r["Purchase_Tier"]:r for r in s["Purchase_Tier"]};order=["Low (0–3)","Mid (4–8)","High (9+)"]
bar(fig.add_subplot(gs[0,1]),order,[ts[t]["Customers"] for t in order],"Observed purchase-frequency segments","Customers",lambda x:str(x),"#305e80",225)
bar(fig.add_subplot(gs[1,0]),["Promoted","Not promoted"],[m["Avg_Promo_Amount"],m["Avg_No_Promo_Amount"]],"Mean transaction amount","Simulated currency units",lambda x:f"{x:.2f}","#247c84",620)
vr={r["Value_Segment"]:r for r in s["Value_Segment"]}
bar(fig.add_subplot(gs[1,1]),["High","Low"],[vr[t]["Customers"] for t in ["High","Low"]],"Historical value segments","Customers",lambda x:str(x),"#305e80",270)
fig.text(.055,.045,"Inactivity: >120 days since last observed purchase; 12 unlabelled customers excluded. Value proxy is observed spend per membership year, not predicted CLV.",fontsize=9.3,color="#59717f")
fig.savefig(ROOT/"assets"/"demo_summary.png",dpi=150,facecolor=fig.get_facecolor());plt.close(fig)

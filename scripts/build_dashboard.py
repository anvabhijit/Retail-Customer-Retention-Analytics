"""Build the self-contained offline dashboard with only the synthetic model fields it needs."""
from pathlib import Path
import csv,json
ROOT=Path(__file__).resolve().parents[1]
def read(name):
    with (ROOT/"data/processed"/f"{name}.csv").open(encoding="utf-8",newline="") as f:return list(csv.DictReader(f))
def main():
    cf=["Customer_ID","Region","Preferred_Channel","Income_Level","Loyalty_Tier","Purchase_Tier","Value_Segment",
        "Churn_Flag","Repeat_Customer","Membership_Spend_Proxy","Points_Earned","Points_Redeemed"]
    tf=["Customer_ID","Store_Type","Product_Category","Amount","Promotion_Applied"]
    cs=[{k:r[k] for k in cf} for r in read("customers")]
    tx=[{k:r[k] for k in tf} for r in read("transactions")]
    for c in cs:
        for k in ["Repeat_Customer","Points_Earned","Points_Redeemed"]:c[k]=int(c[k])
        c["Churn_Flag"]=int(c["Churn_Flag"]) if c["Churn_Flag"]!="" else None
        c["Membership_Spend_Proxy"]=float(c["Membership_Spend_Proxy"])
    for t in tx:t["Amount"]=float(t["Amount"])
    payload=json.dumps({"customers":cs,"transactions":tx},ensure_ascii=False,separators=(",",":"),allow_nan=False).replace("<","\\u003c")
    template=(ROOT/"dashboard/template.html").read_text(encoding="utf-8")
    (ROOT/"dashboard/index.html").write_text(template.replace("__DEMO_PAYLOAD__",payload),encoding="utf-8")
    print("Created dashboard/index.html with fully synthetic data.")
if __name__=="__main__":main()

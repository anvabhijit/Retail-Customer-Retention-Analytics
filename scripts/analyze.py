"""Clean and model the synthetic retail snapshot; export auditable customer/transaction facts."""
from pathlib import Path
from datetime import date
from collections import defaultdict,Counter
from statistics import mean
import csv
import json
import math

ROOT=Path(__file__).resolve().parents[1]
AS_OF=date(2025,9,21)
START=date(2023,9,22)
INACTIVITY_DAYS=120

def read_csv(path):
    with path.open(encoding="utf-8",newline="") as f:return list(csv.DictReader(f))
def write_csv(path,rows,columns=None):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=columns or list(rows[0]));w.writeheader();w.writerows(rows)
def dedup(rows,key):
    """Exact repeats are dropped; conflicting duplicate keys fail rather than choosing silently."""
    index={}
    for r in rows:
        k=r[key].strip()
        if not k:raise ValueError(f"Blank {key}")
        if k in index and index[k]!=r:raise ValueError(f"Conflicting duplicate {key}: {k}")
        index[k]=r
    return index,len(rows)-len(index)
def parse_date(x):
    return date.fromisoformat(x)
def age_group(n):
    return "18–24" if n<25 else "25–34" if n<35 else "35–44" if n<45 else "45–54" if n<55 else "55+"
def tier(n):
    return "Low (0–3)" if n<=3 else "Mid (4–8)" if n<=8 else "High (9+)"
def clean(raw_dir):
    audit={}
    tables={}
    for table,key in [("customers","Customer_ID"),("transactions","Transaction_ID"),("stores","Store_ID"),("loyalty","Customer_ID"),("churn","Customer_ID")]:
        raw=read_csv(raw_dir/f"{table}.csv")
        tables[table],dups=dedup(raw,key)
        audit[f"{table}_raw_rows"]=len(raw);audit[f"{table}_exact_duplicates"]=dups
    customers=tables["customers"];stores=tables["stores"];loyalty=tables["loyalty"];labels=tables["churn"]
    if set(loyalty)!=set(customers) or set(labels)!=set(customers):raise ValueError("Loyalty/label customer keys must exactly match customer dimension")
    for c in customers.values():
        if not 18<=int(c["Age"])<=120 or parse_date(c["Membership_Since"])>=AS_OF:
            raise ValueError("Invalid customer age or membership date")
        l=loyalty[c["Customer_ID"]]
        if not 0<=int(l["Points_Redeemed"])<=int(l["Points_Earned"]):
            raise ValueError("Invalid synthetic loyalty point snapshot")
    rejected=Counter();valid=[];by_customer=defaultdict(list)
    for t in tables["transactions"].values():
        cid,sid=t["Customer_ID"],t["Store_ID"]
        if cid not in customers:rejected["unknown_customer"]+=1;continue
        if sid not in stores:rejected["unknown_store"]+=1;continue
        try:d=parse_date(t["Transaction_Date"]);amount=float(t["Amount"])
        except ValueError:rejected["invalid_date_or_amount"]+=1;continue
        if d<parse_date(customers[cid]["Membership_Since"]):rejected["before_membership"]+=1;continue
        if d<START or d>AS_OF or not math.isfinite(amount) or amount<0:rejected["outside_window_or_invalid_amount"]+=1;continue
        promo=t["Promotion_Applied"].strip().title()
        row={**t,"Amount":round(amount,2),"Promotion_Applied":promo if promo in {"Yes","No"} else "Unknown",
             "Transaction_Year":d.year,"Transaction_Month":d.strftime("%Y-%m"),
             "Store_Type":stores[sid]["Store_Type"],"Store_Region":stores[sid]["Region"],
             "Opening_Year":int(stores[sid]["Opening_Year"])}
        valid.append(row);by_customer[cid].append(row)
    result=[]
    for cid,c in customers.items():
        tx=by_customer[cid];l=loyalty[cid];label=labels[cid]
        mem=parse_date(c["Membership_Since"]);membership_years=(AS_OF-mem).days/365.25
        last=max((parse_date(t["Transaction_Date"]) for t in tx),default=None)
        days=(AS_OF-last).days if last else None
        expected=int(days>INACTIVITY_DAYS) if days is not None else None
        given=int(label["Churn_Flag"]) if label["Churn_Flag"]!="" else None
        if label["Last_Purchase_Date"]!=(last.isoformat() if last else "") or given!=expected:
            raise ValueError(f"Churn label inconsistent with purchase history: {cid}")
        if label["Churn_Reason"]!=("Inactivity" if given==1 else ""):
            raise ValueError(f"Incompatible churn reason: {cid}")
        spend=round(sum(t["Amount"] for t in tx),2)
        result.append({**c,"Age":int(c["Age"]),"Age_Group":age_group(int(c["Age"])),
          "Loyalty_Tier":l["Loyalty_Tier"],"Points_Earned":int(l["Points_Earned"]),"Points_Redeemed":int(l["Points_Redeemed"]),
          "Last_Observed_Purchase":last.isoformat() if last else "", "Churn_Flag":given,
          "Churn_Status":"No observed purchases" if given is None else "Inactive" if given else "Active",
          "Days_Since_Last_Purchase":days,"Membership_Years":round(membership_years,4),"Purchase_Count":len(tx),
          "Purchase_Tier":tier(len(tx)),"Repeat_Customer":int(len(tx)>=2),
          "Total_Spend":spend,"Membership_Spend_Proxy":round(spend/membership_years,2)})
    cutoff=mean(c["Membership_Spend_Proxy"] for c in result)
    for c in result:c["Value_Segment"]="High" if c["Membership_Spend_Proxy"]>cutoff else "Low"
    audit.update({f"rejected_{k}":v for k,v in rejected.items()})
    audit["clean_customers"]=len(result);audit["clean_transactions"]=len(valid)
    audit["unknown_promotion_count"]=sum(t["Promotion_Applied"]=="Unknown" for t in valid)
    audit["unlabelled_customers"]=sum(c["Churn_Flag"] is None for c in result)
    return result,valid,list(stores.values()),audit

def ratio(n,d):return n/d if d else None
def metric(cs,tx):
    labelled=[c for c in cs if c["Churn_Flag"] is not None]
    known_promo=[t for t in tx if t["Promotion_Applied"] in {"Yes","No"}]
    avg=lambda vals:mean(vals) if vals else None
    return {"Customers":len(cs),"Labelled_Customers":len(labelled),"Inactive_Customers":sum(c["Churn_Flag"]==1 for c in labelled),
        "Churn_Rate":ratio(sum(c["Churn_Flag"]==1 for c in labelled),len(labelled)),
        "Repeat_Customers":sum(c["Repeat_Customer"] for c in cs),"Repeat_Rate":ratio(sum(c["Repeat_Customer"] for c in cs),len(cs)),
        "Transactions":len(tx),"Revenue":round(sum(t["Amount"] for t in tx),2),
        "Mean_Membership_Spend_Proxy":avg([c["Membership_Spend_Proxy"] for c in cs]),
        "Promotion_Rate":ratio(sum(t["Promotion_Applied"]=="Yes" for t in known_promo),len(known_promo)),
        "Avg_Promo_Amount":avg([t["Amount"] for t in tx if t["Promotion_Applied"]=="Yes"]),
        "Avg_No_Promo_Amount":avg([t["Amount"] for t in tx if t["Promotion_Applied"]=="No"]),
        "Redemption_Rate":ratio(sum(c["Points_Redeemed"] for c in cs),sum(c["Points_Earned"] for c in cs))}
def summarize(cs,tx):
    idx={c["Customer_ID"]:c for c in cs}
    output={"overall":metric(cs,tx)}
    for k in ("Region","Preferred_Channel","Income_Level","Loyalty_Tier","Age_Group","Purchase_Tier","Value_Segment"):
        blocks=[]
        for v in sorted({c[k] for c in cs}):
            group=[c for c in cs if c[k]==v];ids={c["Customer_ID"] for c in group}
            blocks.append({k:v,**metric(group,[t for t in tx if t["Customer_ID"] in ids]),
               "Avg_Purchases":mean(c["Purchase_Count"] for c in group),"Points_Earned":sum(c["Points_Earned"] for c in group),"Points_Redeemed":sum(c["Points_Redeemed"] for c in group)})
        output[k]=blocks
    blocks=[]
    for typ in sorted({t["Store_Type"] for t in tx}):
        sel=[t for t in tx if t["Store_Type"]==typ]
        ids={t["Customer_ID"] for t in sel}
        cs2=[idx[cid] for cid in ids]
        m=metric(cs2,sel)
        blocks.append({"Store_Type":typ,"Purchasing_Customers":len(ids),"Labelled_Customers":m["Labelled_Customers"],"Churn_Rate":m["Churn_Rate"],"Avg_Amount":mean(t["Amount"] for t in sel)})
    output["store_types"]=blocks
    # Correlation across distinct stores, not transaction-weighted duplicates.
    store_groups=[]
    for sid in sorted({t["Store_ID"] for t in tx}):
        st=[t for t in tx if t["Store_ID"]==sid]
        labelled=[idx[cid] for cid in {t["Customer_ID"] for t in st} if idx[cid]["Churn_Flag"] is not None]
        if len(labelled)>=5:
            store_groups.append((int(st[0]["Opening_Year"]),1-mean(c["Churn_Flag"] for c in labelled)))
    def pearson(pairs):
        if len(pairs)<3:return None
        x,y=zip(*pairs);mx,my=mean(x),mean(y)
        cov=sum((a-mx)*(b-my) for a,b in pairs);ssx=sum((a-mx)**2 for a in x);ssy=sum((b-my)**2 for b in y)
        return cov/math.sqrt(ssx*ssy) if ssx and ssy else None
    output["store_year_correlation"]={"stores":len(store_groups),"pearson_r":pearson(store_groups)}
    loyal={c["Customer_ID"] for c in cs if c["Repeat_Customer"]==1 and c["Churn_Flag"]==0}
    output["active_repeat_categories"]=dict(Counter(t["Product_Category"] for t in tx if t["Customer_ID"] in loyal).most_common())
    return output
def main():
    cs,tx,stores,audit=clean(ROOT/"data/raw_demo")
    dest=ROOT/"data/processed"
    write_csv(dest/"customers.csv",cs);write_csv(dest/"transactions.csv",tx);write_csv(dest/"stores.csv",stores)
    summary={"as_of":AS_OF.isoformat(),"observation_start":START.isoformat(),"synthetic":True,"audit":audit,**summarize(cs,tx)}
    (dest/"summary.json").write_text(json.dumps(summary,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(json.dumps({"audit":audit,"overall":summary["overall"],"store_year_correlation":summary["store_year_correlation"]},indent=2))
if __name__=="__main__":main()

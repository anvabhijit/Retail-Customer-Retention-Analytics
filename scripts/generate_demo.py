"""Generate fully fictional customer, loyalty, transaction, store and churn CSVs."""
from pathlib import Path
from datetime import date,timedelta
import csv
import random

ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/"data/raw_demo"
AS_OF=date(2025,9,21)
START=date(2023,9,22)
rng=random.Random(42)
REGIONS=["North","South","East","West","Central"]
TIERS=["Basic","Plus","Premium","Elite"]
CATEGORIES=["Groceries","Electronics","Apparel","Home & Living"]
TYPES=["Supercenter","Neighborhood Market","Sam's Club","Online"]

def write(name,header,rows):
    DEST.mkdir(parents=True,exist_ok=True)
    with (DEST/f"{name}.csv").open("w",encoding="utf-8",newline="") as f:
        w=csv.writer(f);w.writerow(header);w.writerows(rows)
def rand_date(a,b):
    return a+timedelta(days=rng.randrange((b-a).days+1))

def main():
    stores=[]
    for i in range(50):
        stores.append((f"S{i+1:03}",TYPES[i%4],REGIONS[i%5],rng.randint(1992,2022)))
    customer=[];loyalty=[];churn=[];transactions=[]
    no_history=set(rng.sample(range(300),12))
    counts=[0 if i in no_history else 1 for i in range(300)]
    for i in rng.choices([i for i in range(300) if i not in no_history],weights=[1+(i%7) for i in range(300) if i not in no_history],k=712):
        counts[i]+=1
    txn_id=1
    membership_dates={}
    for i,n in enumerate(counts):
        cid=f"C{i+1:04}"
        region=rng.choice(REGIONS);tier=rng.choices(TIERS,[32,30,23,15])[0]
        channel=rng.choice(["Online","Store"])
        income=rng.choices(["Low","Medium","High"],[25,50,25])[0]
        membership=rand_date(date(2016,1,1),date(2025,3,21))
        membership_dates[cid]=membership
        customer.append((cid,rng.randint(18,69),rng.choice(["Male","Female","Other"]),region,income,membership.isoformat(),channel))
        earned=rng.randint(0,5000)
        redeemed=round(earned*rng.uniform(0,.95))
        loyalty.append((cid,tier,earned,redeemed))
        if not n:
            churn.append((cid,"","",""));continue
        # Simulated inactivity probabilities by tier, not evidence of causal relationships.
        is_inactive=rng.random()<{"Basic":.38,"Plus":.28,"Premium":.20,"Elite":.14}[tier]
        earliest=max(START,membership)
        cutoff=AS_OF-timedelta(days=120)
        # A recent membership cannot have a purchase more than 120 days before its start.
        if earliest>cutoff-timedelta(days=1):is_inactive=False
        last=rand_date(earliest,cutoff-timedelta(days=1)) if is_inactive else rand_date(max(earliest,cutoff),AS_OF)
        days=[last]+[rand_date(earliest,last) for _ in range(n-1)]
        churn.append((cid,last.isoformat(),int(is_inactive),"Inactivity" if is_inactive else ""))
        for d in days:
            preferred=[s for s in stores if (s[1]=="Online")==(channel=="Online")]
            pool=preferred if rng.random()<.8 else stores
            store=rng.choice(pool)
            promo=rng.choice(["Yes","No"])
            category=rng.choice(CATEGORIES)
            amount=round(rng.uniform(12,900)*(1.12 if tier in ("Elite","Premium") else 1),2)
            if txn_id==23:promo=""  # Unknown promotion is retained, not silently counted as 'No'.
            transactions.append((f"T{txn_id:05}",cid,store[0],category,d.isoformat(),amount,promo))
            txn_id+=1
    assert len(transactions)==1000
    customer.append(customer[2]) # exact duplicate customer
    transactions.append(transactions[4]) # exact duplicate transaction
    transactions.append(("T_ORPHAN","C_MISSING","S001","Apparel","2025-01-01",100,"No"))
    cid=customer[0][0]
    transactions.append(("T_PRE_JOIN",cid,"S001","Groceries",(membership_dates[cid]-timedelta(days=1)).isoformat(),30,"No"))
    write("customers",["Customer_ID","Age","Gender","Region","Income_Level","Membership_Since","Preferred_Channel"],customer)
    write("transactions",["Transaction_ID","Customer_ID","Store_ID","Product_Category","Transaction_Date","Amount","Promotion_Applied"],transactions)
    write("stores",["Store_ID","Store_Type","Region","Opening_Year"],stores)
    write("loyalty",["Customer_ID","Loyalty_Tier","Points_Earned","Points_Redeemed"],loyalty)
    write("churn",["Customer_ID","Last_Purchase_Date","Churn_Flag","Churn_Reason"],churn)
    print("Generated a fictional 300-customer dataset, 1,000 valid purchases, and deliberate raw defects.")
if __name__=="__main__":main()

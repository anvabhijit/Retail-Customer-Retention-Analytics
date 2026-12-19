import unittest, sys, tempfile
from pathlib import Path
from datetime import date
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
from analyze import clean,summarize,metric,dedup,read_csv,write_csv,AS_OF,START

class RetentionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.cs,cls.tx,cls.stores,cls.audit=clean(ROOT/"data/raw_demo")
    def test_audit_and_grains(self):
        self.assertEqual((len(self.cs),len(self.tx),len(self.stores)),(300,1000,50))
        self.assertEqual(self.audit["customers_exact_duplicates"],1)
        self.assertEqual(self.audit["transactions_exact_duplicates"],1)
        self.assertEqual(self.audit["rejected_unknown_customer"],1)
        self.assertEqual(self.audit["rejected_before_membership"],1)
        self.assertEqual(self.audit["unknown_promotion_count"],1)
        self.assertEqual(len({c["Customer_ID"] for c in self.cs}),300)
        self.assertEqual(len({t["Transaction_ID"] for t in self.tx}),1000)
    def test_churn_and_repeat(self):
        self.assertEqual(Counter(c["Churn_Flag"] for c in self.cs),{0:220,1:68,None:12})
        m=metric(self.cs,self.tx)
        self.assertEqual(m["Repeat_Customers"],245)
        self.assertAlmostEqual(m["Repeat_Rate"],245/300)
        self.assertAlmostEqual(m["Churn_Rate"],68/288)
        for c in self.cs:
            if c["Churn_Flag"] is None:self.assertEqual(c["Purchase_Count"],0)
            else:self.assertEqual(c["Churn_Flag"],int(c["Days_Since_Last_Purchase"]>120))
    def test_value_and_promotion(self):
        m=metric(self.cs,self.tx)
        self.assertAlmostEqual(m["Revenue"],477630.45,places=2)
        self.assertAlmostEqual(m["Mean_Membership_Spend_Proxy"],492.9370666666667)
        self.assertAlmostEqual(m["Promotion_Rate"],495/999)
        self.assertEqual(sum(c["Purchase_Count"] for c in self.cs),1000)
        self.assertEqual(sum(c["Value_Segment"]=="High" for c in self.cs),81)
        for c in self.cs:self.assertLessEqual(c["Points_Redeemed"],c["Points_Earned"])
    def test_group_and_store_metrics(self):
        s=summarize(self.cs,self.tx)
        for key in ("Region","Preferred_Channel","Income_Level","Loyalty_Tier","Age_Group","Purchase_Tier","Value_Segment"):
            self.assertEqual(sum(r["Customers"] for r in s[key]),300)
            self.assertEqual(sum(r["Transactions"] for r in s[key]),1000)
        self.assertGreater(sum(r["Purchasing_Customers"] for r in s["store_types"]),288)
        self.assertEqual(s["store_year_correlation"]["stores"],50)
        self.assertIsNone(metric([],[])["Churn_Rate"])
    def test_conflicting_duplicate(self):
        with self.assertRaises(ValueError):dedup([{"Id":"1","x":"a"},{"Id":"1","x":"b"}],"Id")
    def test_published_exports(self):
        with tempfile.TemporaryDirectory() as td:
            d=Path(td)
            for name,rows in (("customers",self.cs),("transactions",self.tx),("stores",self.stores)):
                f=d/f"{name}.csv";write_csv(f,rows)
                self.assertEqual(f.read_bytes(),(ROOT/"data"/"processed"/f.name).read_bytes())
if __name__=="__main__":unittest.main()

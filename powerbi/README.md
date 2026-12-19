# Rebuild in Power BI Desktop

The original PBIX includes an embedded data model and a submission video link, so it remains in the private coursework archive. The public version provides typed Power Query sources, DAX definitions and verified CSV model inputs; Power BI Desktop was not available to load or test the M/DAX definitions.

## Data import and model

1. Run the Python workflow from the root (see the main README) or use the already generated `data/processed/` CSVs.
2. Open Power BI Desktop → Transform Data. Create a Text parameter called `DataFolder` with the absolute path to the local `data/processed` directory, for example `C:/Projects/Retail-Customer-Retention-Analytics/data/processed`.
3. Create three blank queries, **Customers**, **Transactions**, and **Stores**. Copy the corresponding **individual** let-expression from [import_queries.pq](import_queries.pq) into the Advanced Editor. Apply the changes. Blanks in inactivity, recency or latest purchase fields must remain null.
4. Create the following relationships, both active and with single-direction filtering from dimension to fact:
   - Customers[Customer_ID] (one) → Transactions[Customer_ID] (many)
   - Stores[Store_ID] (one) → Transactions[Store_ID] (many)
5. The customer dimension already merges one-to-one customer demographics, loyalty snapshot, churn label and observed customer-level metrics. This avoids duplicated customers and ambiguous filter paths. Use customer Region rather than store Region for customer segmentation.
6. Create each measure individually with **New measure**, from [measures.dax](measures.dax). Format the rates as percentages; counts as whole numbers; amount and proxy metrics as decimal simulated currency units. Do not label the membership-spend proxy as predicted CLV.

## Suggested report pages

Use a header on every page indicating a synthetic snapshot as of 2025-09-21, not actual retailer results. Add synchronized Customers[Region], [Preferred_Channel], [Income_Level] and [Loyalty_Tier] slicers across the report.

| Page | Visuals |
|---|---|
| 1 — Retention overview | Cards Total Customers, Inactivity Rate, Repeat Rate, Mean Membership Spend Proxy; bars of inactivity by customer region, income and loyalty tier; status count chart |
| 2 — Loyalty & promotions | Promotion Rate; mean transaction amount with and without promotions; redemption ratio; points earned/redeemed by tier; tier inactivity |
| 3 — Store & channel | Average Transaction Amount by Stores[Store_Type]; Store Visitor Inactivity Rate by store type; Inactivity Rate by Customers[Preferred_Channel]; scatter of store opening year versus Store Visitor Retention Proxy, store ID as detail, labelled visitors as tooltip |
| 4 — Customer segments | Count of customers by purchase tier and value segment; Mean Purchase Frequency by region/age group; active repeat category transactions by product category; Membership_Spend_Proxy by Days_Since_Last_Purchase with Customer_ID as detail; matrix of mean proxy by loyalty tier and region |

Store visitor inactivity explicitly uses a distinct transaction customer set (TREATAS). Multiple store cohorts may overlap. The customer metrics represent the fixed observation period and snapshot, so transaction-date filters alone do not redefine customer purchase tiers or the inactivity label. If you add time slicing, limit it to transaction measures unless you implement a new dated customer snapshot model.

## Verification targets

When no slicer is set, the public synthetic CSVs should give:

- 300 customers; 288 labelled; 68 inactive; 23.61% inactivity rate.
- 245 repeat customers; 81.67% repeat purchase rate.
- 1,000 valid transactions; 477,630.45 total simulated currency units.
- 49.55% promotion coverage among 999 known responses; 46.57% points redemption.
- Mean membership-spend proxy 492.94 simulated currency units per membership year.

The dashboard is a rebuild guide, not a verified PBIX file. For immediate review, open [the offline HTML dashboard](../dashboard/index.html).

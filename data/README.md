# Synthetic retail dataset

All records here are fictional, generated from seed 42 using Python. The raw demo contains no real customer identities, purchases, or employee records. Labels represent simulated inactivity rather than a confirmed business churn event.

## Inputs

| CSV | Grain | Fields |
|---|---|---|
| customers.csv | One raw demographic row per customer (plus a duplicate) | Customer_ID, Age, Gender, Region, Income_Level, Membership_Since, Preferred_Channel |
| transactions.csv | One raw transaction row, including deliberate defects | Transaction_ID, Customer_ID, Store_ID, Product_Category, Transaction_Date, Amount, Promotion_Applied |
| stores.csv | One store | Store_ID, Store_Type, Region, Opening_Year |
| loyalty.csv | One customer loyalty snapshot | Customer_ID, Loyalty_Tier, Points_Earned, Points_Redeemed |
| churn.csv | One customer inactivity snapshot | Customer_ID, Last_Purchase_Date, Churn_Flag, Churn_Reason |

Raw customer rows: 301; raw transaction rows: 1,003; stores: 50; loyalty rows: 300; churn label rows: 300. Exact duplicate customer and transaction records are intentionally included. The transactions also include one unknown customer and one date before membership. The duplicate and invalid rows are excluded, and counts are written to the summary JSON. One unknown promotion remains in the clean transactions. Twelve customers have no observed purchase and their churn labels are blank rather than treated as active or inactive.

## Outputs

- `processed/customers.csv`: one row per unique customer, with joined loyalty and inactivity attributes, age groups, membership years, observed purchase count, repeat flag, last purchase/recency, observed spend, normalized membership-spend proxy and fixed value segment.
- `processed/transactions.csv`: valid transaction data, standardized promotion status, transaction year/month and store attributes.
- `processed/stores.csv`: unique store dimension.
- `processed/summary.json`: cleaning audit, overall KPIs, customer cohorts, store-type visitor metrics, correlation and active-repeat purchase categories.

The synthetic period runs 2023-09-22 through 2025-09-21 inclusive, with membership beginning earlier for some customers. The Python pipeline validates key completeness, rejects conflicting duplicate IDs, impossible membership dates and invalid transaction records, and verifies churn labels against observed purchase recency. The synthetic loyalty points assume a consistent snapshot with no carried-in balance. On genuine datasets, validate the coverage, definitions, key integrity and points accounting before applying any similar rules.

The source Excel files are not distributed. Keep private data and any dashboard containing it outside Git.

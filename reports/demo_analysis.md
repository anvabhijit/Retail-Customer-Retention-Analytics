# Demo customer retention analysis

## Data quality and modeling

Five simulated datasets were consolidated into a 300-row customer dimension, a 1,000-row transaction fact and a 50-row store dimension. One exact duplicate customer and transaction were removed; one transaction referenced an unknown customer and another was before membership. Twelve customers with no purchases remain in the denominator for repeat purchase analysis, but their inactivity labels are unknown. All valid transactions have consistent known membership and store keys.

## Retention and repeat purchasing

Of 288 customers with observed purchases, 68 have not purchased in more than 120 days as of the fixed snapshot, giving a synthetic inactivity rate of 23.61%. Of all 300 customers, 245 made two or more purchases (81.67%). The low-frequency group has 182 customers, the mid-frequency group 108 and the high-frequency group 10. These are distinct customer cohorts rather than an artificial funnel from repeat customers to churned customers; events need not be nested.

| Loyalty tier | Customers | Labelled | Inactivity rate |
|---|---:|---:|---:|
| Basic | 98 | 95 | 36.84% |
| Plus | 104 | 100 | 24.00% |
| Premium | 51 | 49 | 12.24% |
| Elite | 47 | 44 | 6.82% |

These differences were intentionally influenced by the simulation generator and are not causal. Among active repeat customers, the highest category transaction counts are Electronics (203), Groceries (197), Home & Living (184) and Apparel (168).

## Promotion and loyalty

495 out of 999 transactions with known promotion status have a promotion (49.55%). The observed mean transaction amount is 468.03 simulated currency units with promotions and 487.37 without. This is a descriptive comparison, not a randomized promotional impact test; it does not establish statistical significance or profitability. Across customer loyalty snapshots, 46.57% of points earned are redeemed. Investigate actual expiration, redemption rules and balances with authorized business records before making reward changes.

## Channel and store type

Customer-preferred Online and Store cohorts have inactivity rates of 22.30% and 25.00% respectively, amongst customers with known labels. Actual purchases can occur through multiple store types.

| Store type | Labelled distinct visitors | Visitor inactivity | Mean transaction amount |
|---|---:|---:|---:|
| Neighborhood Market | 123 | 21.14% | 475.47 |
| Online | 163 | 22.09% | 478.72 |
| Sam's Club | 105 | 20.00% | 477.82 |
| Supercenter | 131 | 22.14% | 476.95 |

Visitor groups overlap: the table cannot be added to obtain total customers. The illustrative Pearson correlation between opening year and retention proxy across 50 stores with at least five labelled visitors is approximately −0.101. The metric is descriptive: shared customer populations and other confounders prevent causal interpretation.

## Customer value

The mean historical membership-spend proxy is 492.94 currency units per year across all 300 customers. 81 customers are above this full-cohort mean (high value); 219 are at or below it. The high-value group's mean proxy is 1,222.72 compared with 223.02 for the low-value group. The formula is not predictive CLV. Membership duration may be longer than the observed purchase window, which biases comparisons between older and newer memberships.

## Recommendations for a genuine analysis

1. Use a validated business inactivity or churn definition and observe dated outcomes; distinguish never-purchased users from churned users.
2. Compare retention in verified customer groups and prioritize testing interventions for high-value inactive customers, while accounting for membership age, region and purchase mix.
3. Evaluate targeted promotions and loyalty improvements through controlled experiments with margin, redemption cost and subsequent retention measures.

No actual business improvement, forecast, causal effect or retailer finding is established. All results in this report are synthetic.

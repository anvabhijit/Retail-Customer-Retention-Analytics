# Retail Customer Retention Analytics

Customer retention and loyalty analytics using a relational customer/transaction model, Power Query, DAX, Python and an interactive offline reporting demo. Based on an original Internshala coursework project with a Walmart-themed retention brief. This is an independent educational portfolio project, not a Walmart system or verified business report.

> **Public data:** All customer-level data in this repository is fully synthetic (seed 42). The original five Excel files contain customer-level attributes and purchase histories; their provenance and publication permissions could not be verified, so they are kept in the private source archive. All public metrics and charts describe the fictional 2023-09-22 to 2025-09-21 observation window.

![Synthetic customer retention summary](assets/demo_summary.png)

**Interactive demo:** Download or clone the repository and open [dashboard/index.html](dashboard/index.html) in a browser. The file works offline and includes Region, Preferred Channel, Income Group, and Loyalty Tier filters. It is a standalone demo, not a live Power BI report.

## Analysis

| Area | Implementation |
|---|---|
| Modeling and validation | Five raw CSV tables, exact duplicate checks, reference/date validation, one customer snapshot and transaction facts |
| Churn and retention | Fixed 120-day inactivity proxy; customer segmentation by region, income, channel and tier |
| Repeat purchases | Observed purchase count tiers (0–3, 4–8, 9+); repeat rate; product categories of active repeat buyers |
| Promotions and loyalty | Promotion coverage, mean transaction amount by promotion, points redemption and tier inactivity |
| Store and channel | Distinct store-type visitors, average transaction amount, customer channel preferences and store-year relationship |
| Customer value | Historical observed spend per membership year, high/low value profile, recency |
| Reporting | Filterable web demo, summary chart, analysis report, Power Query import definitions and DAX source |

## Synthetic demo results

| KPI | Result |
|---|---:|
| Valid customers | 300 |
| Valid transactions | 1,000 |
| Labelled customers | 288 |
| Inactive customers | 68 |
| Inactivity rate (churn proxy) | 23.61% |
| Repeat customers | 245 |
| Repeat purchase rate | 81.67% |
| Promotion share of known responses | 49.55% |
| Loyalty points redeemed / earned | 46.57% |
| Mean membership-spend proxy | 492.94 currency units/year |

See [the demonstration report](reports/demo_analysis.md) for cohort results, analytical recommendations and limitations.

## Getting started

Python 3.10+ is sufficient for the synthetic data and offline reporting pipeline; no extra packages are needed for the core analysis. In the repository folder:

```powershell
python scripts/generate_demo.py
python scripts/analyze.py
python scripts/build_dashboard.py
python -m unittest discover -s tests -v
```

Open `dashboard/index.html`. The generator rewrites the five synthetic raw tables, the analysis outputs clean model tables and a JSON summary, and the dashboard build embeds a minimal subset of the synthetic fields. No credentials, database server, API, hosting account or internet connection is needed.

To run the standalone dashboard logic tests (optional, requires Node.js):

```powershell
node tests/test_dashboard.js
```

To regenerate the static summary image:

```powershell
python -m pip install -r requirements.txt
python scripts/generate_summary_chart.py
```

## Power BI Desktop

Follow the [Power BI reconstruction guide](powerbi/README.md) to load the clean CSVs, configure the star-style model and assemble four report pages. The [Power Query M source](powerbi/import_queries.pq) and [DAX measures](powerbi/measures.dax) are included as editable text. The original PBIX has an embedded customer model and a submission video link; it is not redistributed. A new PBIX cannot be verified here, so the repository provides the rebuild sources rather than claiming a tested Power BI binary.

### Data model

```text
Customer demographics ──┐
Loyalty snapshot ───────┼── Customers (one row per customer)
Churn labels ───────────┘           1 │
                                     │ *
                                 Transactions
                                     * │
                                       │ 1
                                   Stores
```

Customers and Stores each filter the transaction fact one way. Customer demographics, loyalty and churn data are merged on unique customer ID. Store visitor churn uses the distinct set of selected transaction customers, not a transaction-weighted churn average.

## Definitions

- **Inactivity / churn proxy:** more than 120 days since the last observed purchase at the fixed snapshot. Customers with no observed purchase have unknown labels and are excluded from the inactivity denominator. The label is generated from the purchase history, not a confirmed cancellation or predictive model.
- **Repeat purchase rate:** customers with at least two observed purchases divided by all customers in the selected demographic cohort, including zero-purchase customers.
- **Promotion share:** promoted transactions divided by transactions with a known promotion response; blank/unknown is not counted as “No”.
- **Redemption ratio:** total redeemed points divided by total earned points in the customer snapshot, not the average of individual percentages.
- **Membership-spend proxy:** observed spend divided by (snapshot date − membership start) / 365.25 days. This preserves the original exercise's CLV-style formula but renames it accurately. Transactions cover a limited window; historical membership may predate that window. No predicted lifetime, margin, discounting or future retention is modeled.
- **High value:** membership-spend proxy strictly above the global full-cohort mean, fixed for the snapshot. The value classification does not change with customer slicers.

## Repository layout

```text
archive/          Redacted historical report text, not validated demo findings
assets/           Generated synthetic summary image
dashboard/        Self-contained offline HTML and its template
data/raw_demo/    Five fully fictional CSV tables with deliberate quality issues
data/processed/   Three analysis-ready model tables and summary JSON
powerbi/          Power Query source, DAX measures and reconstruction guide
reports/          Demo findings and analytical recommendations
scripts/          Data generation, cleaning/analysis, dashboard and chart build
tests/            Python unit tests and dashboard JavaScript calculation tests
```

## Original work and limitations

The original Power BI layout, five Excel files and report were reviewed. Customer-level source records were not republished. Source checks revealed 100 transactions dated before recorded membership, last-purchase dates differing from observed transaction maxima for 293 customers with purchase history, and churn reasons populated for active customers. Differences may reflect inconsistent source definitions or incomplete observation history and cannot be resolved without provenance. The original report is included as a [redacted historical transcription](archive/original_report_redacted.md) with an explicit disclaimer; its past results and claims are not presented as revised findings. The assignment PDF and submission video link are excluded.

The simulated relationships are deliberately generated and do not establish that loyalty, promotions, store age, or customer traits cause churn. Genuine churn would require a validated business definition, dated outcome snapshots and longitudinal data. Store cohorts may overlap; do not add visitor counts across store types.

**Validation:** Six Python unit tests passed; regenerated CSVs matched the committed model exports; JavaScript calculations, all four filters, combined filters, reset and empty cohorts passed a dependency-free DOM-stub test. A real browser render could not be tested because the local browser executable was unavailable. Power BI M/DAX and report assembly require testing in Power BI Desktop.

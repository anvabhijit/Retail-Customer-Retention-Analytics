# Historical coursework report — archived text

> This is a redacted transcription of the supplied historical coursework report. It is not the result of the revised synthetic analysis. Historical claims about real retailer operations, statistical significance, store-age relationships and CLV have not been validated. The source video link is excluded.

**Walmart Customer Retention Analytics Project Report**

## Project Overview

This project analyzes Walmart's customer retention data using Power BI. It evaluates customer churn, loyalty program effectiveness, and channel performance. The aim is to consolidate scattered data sources and deliver real-time insights to help Walmart understand customer attrition and improve retention strategies. An interactive dashboard with multiple pages of visualizations and key performance indicators was created using Power BI.

## Task 1: Data Modeling & Cleaning

Data Processing Steps

Five datasets were loaded and transformed in Power Query: Customer_Demographics, Customer_Transactions, Store_Locations, Loyalty_Program, and Churn_Labelled_Customers. Duplicates and missing values were handled, and data types were standardized. Calculated columns such as Membership_Duration and Transaction_Year/Month were created. Relationships were established between datasets to form a coherent data model.

Recommendations

• Maintain consistent data formats across datasets.• Implement automated data validation checks.• Develop a data dictionary for consistent understanding of fields.

## Task 2: Churn & Retention Metrics

Analysis

Churn Rate KPI was created as (Churned Customers / Total Customers) × 100. Churn was analyzed by Region, Income Group, Channel, and Loyalty Tier using various charts.

Key Findings

• Overall churn rate: 49.67%.• Churn varies significantly across customer segments.• Funnel chart reveals a major drop between total and repeat customers.

Recommendations

• Target retention strategies for high-churn segments.• Personalize campaigns for at-risk customers.• Create early warning indicators for churn prediction.

## Task 3: Repeat Purchase Analysis

Analysis

Customers were segmented into tiers based on purchase frequency (Low: 0–3, Mid: 4–8, High: 9+). Patterns were analyzed across Region, Age Group, and Loyalty Tier.

Key Findings

• Loyal customers buy different products compared to average shoppers.• Regional and demographic differences influence purchase frequency.• High-tier customers show distinct purchasing behavior.

Recommendations

• Customize marketing strategies per customer segment.• Promote high-margin products favored by loyal buyers.• Conduct region-specific marketing campaigns.

## Task 4: Promotion & Loyalty Impact

Analysis

49% of transactions included promotions. Average purchase amounts were compared, showing minimal difference ($516.30 vs $516.23). Churn rates and points redemption behavior were analyzed by loyalty tier.

Key Findings

• Promotions don’t significantly impact purchase amounts.• Elite loyalty tier has the highest churn.• Customers earn more points than they redeem.

Recommendations

• Redesign promotions to encourage larger basket sizes.• Launch retention programs for elite members.• Improve point redemption systems and awareness campaigns.

## Task 5: Store & Channel Performance vs Retention

Analysis

Store data was merged with transactions to analyze performance by store type and customer channel preferences. Retention was studied against store opening years.

Key Findings

• Store types differ in average transaction amounts.• Churn rates vary between online and in-store customers.• Store age does not strongly impact retention.

Recommendations

• Optimize store formats using performance data.• Develop channel-specific retention strategies.• Investigate other retention drivers beyond store age.

## Task 6: Customer Lifetime Value (CLV) Analysis

Analysis

CLV was calculated as Total Amount Spent / Membership Duration (Years). Customers were segmented into High and Low CLV groups around the average CLV of 897.18. CLV was visualized by Loyalty Tier and Region.

Key Findings

• CLV varies significantly by segment.• Recent purchases correlate with higher CLV.• CLV distribution differs by region and loyalty tier.

Recommendations

• Focus retention on high-CLV customers.• Implement strategies to grow CLV among low-value customers.• Tailor programs to regional customer value patterns.

## Task 7: Final Dashboard & Executive Summary

Dashboard Structure

The Power BI report includes four pages:1. KPIs (Churn, CLV, Repeat Rate)2. Loyalty & Promotion Impact3. Store/Channel Insights4. Customer Segmentation

Top 3 Recommendations for Walmart

1. Prioritize retention for elite members through exclusive offers and surveys.2. Revamp loyalty programs to boost point redemption using low-threshold rewards and ‘Double Value Days’.3. Rework promotion strategy to target profitability with multi-buy and ‘Spend X, get Y off’ campaigns.

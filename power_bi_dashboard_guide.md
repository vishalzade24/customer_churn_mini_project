# Power BI Dashboard Guide

## Data
Import `customers_cleaned.csv` (or `customers.csv`) into Power BI Desktop.
Check data types:
- customer_id: Text
- gender: Text
- tenure_months: Whole number
- contract: Text
- monthly_charges: Decimal number
- churn: Text

## DAX measures
```DAX
Total Customers = DISTINCTCOUNT(customers[customer_id])

Churned Customers =
CALCULATE([Total Customers], customers[churn] = "Yes")

Retained Customers =
CALCULATE([Total Customers], customers[churn] = "No")

Churn Rate =
DIVIDE([Churned Customers], [Total Customers], 0)

Average Monthly Charges =
AVERAGE(customers[monthly_charges])

Average Tenure =
AVERAGE(customers[tenure_months])
```
Format `Churn Rate` as Percentage.

## One-page layout
Top row: Total Customers | Churned Customers | Churn Rate | Average Monthly Charges

Middle row:
1. Clustered column chart: Contract on X-axis, customer count as values, Churn as legend.
2. Donut chart: Churn as legend, customer count as values.
3. Bar chart: Gender on axis, customer count as values, Churn as legend.

Bottom row:
1. Column chart: Tenure group on axis, customer count as values, Churn as legend.
2. Table: Customer ID, Contract, Tenure, Monthly Charges, Churn.

## Optional calculated column
```DAX
Tenure Group =
SWITCH(
    TRUE(),
    customers[tenure_months] <= 6, "0-6 months",
    customers[tenure_months] <= 12, "7-12 months",
    "13+ months"
)
```

## Slicers
Contract, Gender, Tenure Group.

## Design
Use a clean light background, consistent two-color churn status, clear titles, and avoid unnecessary visuals. Add a text box: "Sample dataset: 10 synthetic customers".

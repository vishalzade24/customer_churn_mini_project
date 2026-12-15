# Customer Churn Analysis — Mini End-to-End Data Analyst Project

## Business problem
A small telecom company wants to understand why customers leave and which customer groups need retention attention.

## Files
- `customers.csv` — original synthetic dataset (10 rows)
- `analysis.sql` — MySQL table setup, data checks, KPIs and analysis queries
- `analysis.py` — Python cleaning, analysis, charts and cleaned CSV export
- `power_bi_dashboard_guide.md` — dashboard layout, measures and interpretation
- `interview_explanation.md` — simple project explanation for interviews

## Tools
Excel (inspect/clean), MySQL (query), Python (Pandas/Matplotlib), Power BI (dashboard).

## Suggested execution order
1. Open `customers.csv` in Excel. Check duplicates, blanks, spelling and data types.
2. Create the MySQL database and table using `analysis.sql`. Import the CSV using MySQL Workbench.
3. Run the SQL queries one by one.
4. Put `customers.csv` and `analysis.py` in the same folder. Run `python analysis.py`.
5. Import `customers_cleaned.csv` into Power BI and build the dashboard using the guide.

## Important limitation
This is a tiny synthetic practice dataset, not a statistically reliable business study. Ten records are enough to learn the workflow, but real analysis needs a much larger dataset and more variables (e.g. support calls, payment method, internet service, complaints, discounts and customer lifetime value).

## Initial findings from this sample
- 10 customers in total; 5 churned; sample churn rate = 50%.
- 5 of 6 monthly-contract customers churned (83.3%), while 0 of 4 yearly-contract customers churned.
- All 4 yearly-contract customers stayed.
- Average monthly charges were 85 for churned customers and 56 for retained customers in this sample.
- These are patterns in this small sample, not proof that contract type or price causes churn.

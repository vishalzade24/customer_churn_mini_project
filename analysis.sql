-- Customer Churn Analysis | MySQL
CREATE DATABASE IF NOT EXISTS churn_project;
USE churn_project;

DROP TABLE IF EXISTS customers;
CREATE TABLE customers (
    customer_id VARCHAR(10) PRIMARY KEY,
    gender VARCHAR(10),
    tenure_months INT,
    contract VARCHAR(20),
    monthly_charges DECIMAL(10,2),
    churn VARCHAR(3)
);

-- Import customers.csv into this table using MySQL Workbench's Table Data Import Wizard.
-- Basic data checks
SELECT * FROM customers;
SELECT COUNT(*) AS total_customers FROM customers;
SELECT COUNT(*) AS duplicate_ids
FROM (SELECT customer_id FROM customers GROUP BY customer_id HAVING COUNT(*) > 1) d;
SELECT * FROM customers
WHERE customer_id IS NULL OR tenure_months IS NULL
   OR contract IS NULL OR monthly_charges IS NULL OR churn IS NULL;

-- 1. Overall churn
SELECT
  COUNT(*) AS total_customers,
  SUM(CASE WHEN churn = 'Yes' THEN 1 ELSE 0 END) AS churned_customers,
  ROUND(100.0 * SUM(CASE WHEN churn = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS churn_rate_pct
FROM customers;

-- 2. Churn by contract
SELECT contract, COUNT(*) AS customers,
       SUM(CASE WHEN churn = 'Yes' THEN 1 ELSE 0 END) AS churned,
       ROUND(100.0 * SUM(CASE WHEN churn = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) AS churn_rate_pct
FROM customers
GROUP BY contract;

-- 3. Average monthly charges by churn status
SELECT churn, ROUND(AVG(monthly_charges), 2) AS avg_monthly_charges
FROM customers
GROUP BY churn;

-- 4. Churn by tenure group
SELECT
  CASE WHEN tenure_months <= 6 THEN '0-6 months'
       WHEN tenure_months <= 12 THEN '7-12 months'
       ELSE '13+ months' END AS tenure_group,
  COUNT(*) AS customers,
  SUM(CASE WHEN churn = 'Yes' THEN 1 ELSE 0 END) AS churned
FROM customers
GROUP BY tenure_group
ORDER BY MIN(tenure_months);

-- 5. Customer list for retention follow-up
SELECT *
FROM customers
WHERE churn = 'Yes'
ORDER BY monthly_charges DESC;

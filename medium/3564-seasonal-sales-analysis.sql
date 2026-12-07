-- LeetCode 3564. Seasonal Sales Analysis — Medium
-- https://leetcode.com/problems/seasonal-sales-analysis/
-- Submission 2211213445 — Accepted, MySQL

-- My thinking:
-- I map each sale's month to its season with a CASE expression, then total
-- quantity and revenue per season and category. A ROW_NUMBER ranking per
-- season by quantity, then revenue, then category name picks the top category
-- per season, and I order the four seasons alphabetically.
WITH seasonal AS (SELECT CASE WHEN MONTH(sale_date) IN (12, 1, 2) THEN 'Winter' WHEN MONTH(sale_date) IN (3, 4, 5) THEN 'Spring' WHEN MONTH(sale_date) IN (6, 7, 8) THEN 'Summer' ELSE 'Fall' END AS season, p.category, SUM(s.quantity) AS total_quantity, SUM(s.quantity * s.price) AS total_revenue FROM sales s JOIN products p ON p.product_id = s.product_id GROUP BY season, p.category), ranked AS (SELECT season, category, total_quantity, total_revenue, ROW_NUMBER() OVER (PARTITION BY season ORDER BY total_quantity DESC, total_revenue DESC, category ASC) AS rn FROM seasonal) SELECT season, category, total_quantity, total_revenue FROM ranked WHERE rn = 1 ORDER BY season ASC;

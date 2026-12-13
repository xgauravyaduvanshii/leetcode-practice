-- LeetCode 3657. Find Loyal Customers — Medium
-- https://leetcode.com/problems/find-loyal-customers/
-- Submission 2211222197 — Accepted, MySQL

-- My thinking:
-- I group all transactions by customer and check three things: at least
-- three purchases, at least 30 days between the first and last transaction,
-- and a refund rate below 20%, where the rate is refunds divided by all
-- transactions. Customers passing all three are loyal, and I list them by
-- customer id.
SELECT customer_id
FROM customer_transactions
GROUP BY customer_id
HAVING SUM(transaction_type = 'purchase') >= 3
   AND DATEDIFF(MAX(transaction_date), MIN(transaction_date)) >= 30
   AND SUM(transaction_type = 'refund') / COUNT(*) < 0.2
ORDER BY customer_id ASC;

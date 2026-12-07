-- LeetCode 3521. Find Product Recommendation Pairs — Medium
-- https://leetcode.com/problems/find-product-recommendation-pairs/
-- Submission 2211212783 — Accepted, MySQL

-- My thinking:
-- I pair up products bought by the same customer with a self-join on user_id
-- and product_id < product_id so each unordered pair appears once, join
-- ProductInfo twice for the categories, then count distinct customers per
-- pair, keep pairs with at least 3, and order by customer count descending,
-- then the product ids.
SELECT p1.product_id AS product1_id, p2.product_id AS product2_id, pi1.category AS product1_category, pi2.category AS product2_category, COUNT(DISTINCT p1.user_id) AS customer_count FROM ProductPurchases p1 JOIN ProductPurchases p2 ON p1.user_id = p2.user_id AND p1.product_id < p2.product_id JOIN ProductInfo pi1 ON pi1.product_id = p1.product_id JOIN ProductInfo pi2 ON pi2.product_id = p2.product_id GROUP BY p1.product_id, p2.product_id, pi1.category, pi2.category HAVING COUNT(DISTINCT p1.user_id) >= 3 ORDER BY customer_count DESC, product1_id ASC, product2_id ASC;

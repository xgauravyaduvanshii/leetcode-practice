-- LeetCode 3626. Find Stores with Inventory Imbalance — Medium
-- https://leetcode.com/problems/find-stores-with-inventory-imbalance/
-- Submission 2211220491 — Accepted, MySQL

-- My thinking:
-- I rank each store's products by price both ways so I can pick out the most
-- expensive and the cheapest product per store, and I count how many
-- different products the store carries. A store counts as imbalanced when it
-- has at least three products and the most expensive product's quantity is
-- lower than the cheapest product's quantity. The ratio is the cheapest
-- quantity divided by the most expensive quantity, rounded to two decimals,
-- and I order by that ratio descending, then by store name.
WITH ranked AS (
    SELECT
        store_id,
        product_name,
        quantity,
        price,
        ROW_NUMBER() OVER (PARTITION BY store_id ORDER BY price DESC) AS rn_exp,
        ROW_NUMBER() OVER (PARTITION BY store_id ORDER BY price ASC) AS rn_cheap,
        COUNT(*) OVER (PARTITION BY store_id) AS product_count
    FROM inventory
),
agg AS (
    SELECT
        store_id,
        MAX(CASE WHEN rn_exp = 1 THEN product_name END) AS most_exp_product,
        MAX(CASE WHEN rn_exp = 1 THEN quantity END) AS most_expensive_quantity,
        MAX(CASE WHEN rn_cheap = 1 THEN product_name END) AS cheapest_product,
        MAX(CASE WHEN rn_cheap = 1 THEN quantity END) AS cheapest_quantity,
        MAX(product_count) AS product_count
    FROM ranked
    GROUP BY store_id
)
SELECT
    s.store_id,
    s.store_name,
    s.location,
    a.most_exp_product,
    a.cheapest_product,
    ROUND(a.cheapest_quantity / a.most_expensive_quantity, 2) AS imbalance_ratio
FROM stores s
JOIN agg a ON a.store_id = s.store_id
WHERE a.product_count >= 3
  AND a.most_expensive_quantity < a.cheapest_quantity
ORDER BY imbalance_ratio DESC, s.store_name ASC;

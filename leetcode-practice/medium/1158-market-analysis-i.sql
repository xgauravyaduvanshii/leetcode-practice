-- LeetCode 1158. Market Analysis I — Medium
-- https://leetcode.com/problems/market-analysis-i/
-- Submission 2211422000 — Accepted, MySQL

-- My thinking:
-- I LEFT JOIN each user to their orders from 2019 only, so
-- users with no 2019 order still appear with a count of 0.
-- Counting the order id counts only the matched orders.
SELECT u.user_id AS buyer_id, u.join_date, COUNT(o.order_id) AS orders_in_2019
FROM Users u
LEFT JOIN Orders o ON u.user_id = o.buyer_id AND YEAR(o.order_date) = 2019
GROUP BY u.user_id, u.join_date;

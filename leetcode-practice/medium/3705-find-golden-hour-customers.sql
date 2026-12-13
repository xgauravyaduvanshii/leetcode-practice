-- LeetCode 3705. Find Golden Hour Customers — Medium
-- https://leetcode.com/problems/find-golden-hour-customers/
-- Submission 2211223065 — Accepted, MySQL

-- My thinking:
-- I group orders by customer and count how many fall in the peak-hour
-- windows 11:00-13:59 and 18:00-20:59 using the hour of the timestamp. A
-- customer qualifies with at least three orders, at least 60% of them in
-- peak hours, at least half of their orders rated, and an average rating of
-- 4.0 or more. The peak-hour percentage is rounded to the nearest whole
-- number, the average rating to two decimals, and I order by average rating
-- descending, then by customer id descending.
SELECT
    customer_id,
    COUNT(*) AS total_orders,
    ROUND(100 * SUM(CASE WHEN HOUR(order_timestamp) IN (11, 12, 13, 18, 19, 20) THEN 1 ELSE 0 END) / COUNT(*), 0) AS peak_hour_percentage,
    ROUND(AVG(order_rating), 2) AS average_rating
FROM restaurant_orders
GROUP BY customer_id
HAVING COUNT(*) >= 3
   AND SUM(CASE WHEN HOUR(order_timestamp) IN (11, 12, 13, 18, 19, 20) THEN 1 ELSE 0 END) / COUNT(*) >= 0.6
   AND COUNT(order_rating) / COUNT(*) >= 0.5
   AND AVG(order_rating) >= 4.0
ORDER BY average_rating DESC, customer_id DESC;

-- LeetCode 3497. Analyze Subscription Conversion — Medium
-- https://leetcode.com/problems/analyze-subscription-conversion/
-- Submission 2211210596 — Accepted, MySQL

-- My thinking:
-- A user only counts as converted if they have both a free_trial activity
-- and a paid one, so I group by user and require both types with a HAVING
-- clause. The averages come from conditional AVG over the matching activity
-- type, rounded to two decimals.
SELECT user_id, ROUND(AVG(CASE WHEN activity_type = 'free_trial' THEN activity_duration END), 2) AS trial_avg_duration, ROUND(AVG(CASE WHEN activity_type = 'paid' THEN activity_duration END), 2) AS paid_avg_duration FROM UserActivity GROUP BY user_id HAVING SUM(activity_type = 'free_trial') > 0 AND SUM(activity_type = 'paid') > 0 ORDER BY user_id ASC;

-- LeetCode 3580. Find Consistently Improving Employees — Medium
-- https://leetcode.com/problems/find-consistently-improving-employees/
-- Submission 2211214227 — Accepted, MySQL

-- My thinking:
-- I number each employee's reviews newest-first and keep the latest three,
-- then compare the three ratings in chronological order: they must strictly
-- increase. The improvement score is the latest rating minus the earliest
-- of the three, and I order by that score descending, then by name.
WITH ranked AS (SELECT employee_id, rating, ROW_NUMBER() OVER (PARTITION BY employee_id ORDER BY review_date DESC) AS rn, COUNT(*) OVER (PARTITION BY employee_id) AS n FROM performance_reviews), last3 AS (SELECT employee_id, MAX(CASE WHEN rn = 3 THEN rating END) AS r1, MAX(CASE WHEN rn = 2 THEN rating END) AS r2, MAX(CASE WHEN rn = 1 THEN rating END) AS r3, MAX(n) AS n FROM ranked WHERE rn <= 3 GROUP BY employee_id) SELECT e.employee_id, e.name, (l.r3 - l.r1) AS improvement_score FROM last3 l JOIN employees e ON e.employee_id = l.employee_id WHERE l.n >= 3 AND l.r1 < l.r2 AND l.r2 < l.r3 ORDER BY improvement_score DESC, e.name ASC;

-- LeetCode 3611. Find Overbooked Employees — Medium
-- https://leetcode.com/problems/find-overbooked-employees/
-- Submission 2211219041 — Accepted, MySQL

-- My thinking:
-- I group each employee's meetings by calendar week starting on Monday,
-- using YEARWEEK with mode 3, and add up the hours. A week counts as
-- meeting-heavy when it totals more than 20 hours. I then count how many
-- heavy weeks each employee has and keep only those with at least two,
-- ordering by the heavy-week count descending and then by name.
SELECT
    e.employee_id,
    e.employee_name,
    e.department,
    COUNT(*) AS meeting_heavy_weeks
FROM employees e
JOIN (
    SELECT employee_id
    FROM meetings
    GROUP BY employee_id, YEARWEEK(meeting_date, 3)
    HAVING SUM(duration_hours) > 20
) w ON w.employee_id = e.employee_id
GROUP BY e.employee_id, e.employee_name, e.department
HAVING COUNT(*) >= 2
ORDER BY meeting_heavy_weeks DESC, e.employee_name ASC;

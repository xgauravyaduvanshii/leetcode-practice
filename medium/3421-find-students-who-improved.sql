-- LeetCode 3421. Find Students Who Improved — Medium
-- https://leetcode.com/problems/find-students-who-improved/
-- Submission 2211208943 — Accepted, MySQL

-- My thinking:
-- For each student and subject I need the earliest and latest scores, so I
-- number each student's exams by date in both directions with ROW_NUMBER
-- and count the exams. Then I pick the first and last scores per group and
-- keep only groups with at least two exams whose latest score is higher
-- than the first, ordered by student and subject.
WITH t AS (SELECT student_id, subject, score, ROW_NUMBER() OVER (PARTITION BY student_id, subject ORDER BY exam_date) AS rn_first, ROW_NUMBER() OVER (PARTITION BY student_id, subject ORDER BY exam_date DESC) AS rn_last, COUNT(*) OVER (PARTITION BY student_id, subject) AS n FROM Scores), p AS (SELECT student_id, subject, MAX(CASE WHEN rn_first = 1 THEN score END) AS first_score, MAX(CASE WHEN rn_last = 1 THEN score END) AS latest_score, MAX(n) AS n FROM t GROUP BY student_id, subject) SELECT student_id, subject, first_score, latest_score FROM p WHERE n >= 2 AND latest_score > first_score ORDER BY student_id ASC, subject ASC;

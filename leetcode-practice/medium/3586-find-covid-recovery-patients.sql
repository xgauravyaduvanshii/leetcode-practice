-- LeetCode 3586. Find COVID Recovery Patients — Medium
-- https://leetcode.com/problems/find-covid-recovery-patients/
-- Submission 2211215521 — Accepted, MySQL

-- My thinking:
-- I take each patient's first positive test date, then the first negative
-- test strictly after that date — the 'after' matters because a negative
-- before the positive doesn't count. The recovery time is the day difference
-- between those two dates, ordered by recovery time then patient name.
WITH pos AS (SELECT patient_id, MIN(test_date) AS pos_date FROM covid_tests WHERE result = 'Positive' GROUP BY patient_id), neg AS (SELECT c.patient_id, MIN(c.test_date) AS neg_date FROM covid_tests c JOIN pos ON pos.patient_id = c.patient_id WHERE c.result = 'Negative' AND c.test_date > pos.pos_date GROUP BY c.patient_id) SELECT p.patient_id, p.patient_name, p.age, DATEDIFF(n.neg_date, pos.pos_date) AS recovery_time FROM patients p JOIN pos ON pos.patient_id = p.patient_id JOIN neg n ON n.patient_id = p.patient_id ORDER BY recovery_time ASC, p.patient_name ASC;

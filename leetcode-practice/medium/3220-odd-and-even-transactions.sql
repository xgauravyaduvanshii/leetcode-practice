-- LeetCode 3220. Odd and Even Transactions — Medium
-- https://leetcode.com/problems/odd-and-even-transactions/
-- Submission 2211208314 — Accepted, MySQL

-- My thinking:
-- I need one row per transaction date, so I group by transaction_date.
-- For each date I add up the odd amounts and the even amounts separately
-- with conditional SUMs — amount % 2 <> 0 marks an odd amount — and use 0
-- for the missing side so a date with only even (or only odd) transactions
-- still shows 0. Finally I order by the date.
SELECT transaction_date, SUM(CASE WHEN amount % 2 <> 0 THEN amount ELSE 0 END) AS odd_sum, SUM(CASE WHEN amount % 2 = 0 THEN amount ELSE 0 END) AS even_sum FROM transactions GROUP BY transaction_date ORDER BY transaction_date ASC;

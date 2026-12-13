-- LeetCode 1393. Capital Gain/Loss — Medium
-- https://leetcode.com/problems/capital-gainloss/
-- Submission 2211423186 — Accepted, MySQL

-- My thinking:
-- Each buy subtracts its price and each sell adds it, so
-- one conditional SUM per stock is the capital gain or loss.
SELECT stock_name, SUM(CASE WHEN operation = 'Buy' THEN -price ELSE price END) AS capital_gain_loss
FROM Stocks
GROUP BY stock_name;

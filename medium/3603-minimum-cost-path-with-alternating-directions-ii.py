# LeetCode 3603. Minimum Cost Path with Alternating Directions II — Medium
# https://leetcode.com/problems/minimum-cost-path-with-alternating-directions-ii/
# Submission 2207869735 — Accepted, Python3 (713/713)
#
# My thinking: entering cell (i, j) always costs (i + 1) * (j + 1),
# and the path must alternate move, wait, move, wait, ... — so
# every cell on the path except the start and the destination is
# waited on exactly once, paying its waitCost. The total is the
# sum of the entry costs along the path plus the waitCost of every
# path cell except the start and the destination. Entry costs are
# positive, so the cheapest path is a shortest path in the grid:
# dp[i][j] = min(dp[i-1][j], dp[i][j-1]) + entry(i, j) +
# waitCost[i][j], with dp[0][0] = 1. Only one row is kept. The
# destination's wait is never paid, so I subtract
# waitCost[m-1][n-1] at the end. O(m * n) time, O(n) space.
from typing import List


class Solution:
    def minCost(self, m: int, n: int, waitCost: List[List[int]]) -> int:
        INF = float("inf")
        dp = [INF] * n
        for i in range(m):
            for j in range(n):
                if i == 0 and j == 0:
                    dp[j] = 1
                    continue
                best = INF
                if i > 0:
                    best = min(best, dp[j])
                if j > 0:
                    best = min(best, dp[j - 1])
                dp[j] = best + (i + 1) * (j + 1) + waitCost[i][j]
        return dp[n - 1] - waitCost[m - 1][n - 1]

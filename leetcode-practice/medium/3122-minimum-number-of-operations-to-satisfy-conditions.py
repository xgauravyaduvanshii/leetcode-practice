# LeetCode 3122. Minimum Number of Operations to Satisfy Conditions — Medium
# https://leetcode.com/problems/minimum-number-of-operations-to-satisfy-conditions/
# Submission 2206709330 — Accepted, Python3
#
# My thinking: each column must end up all one digit, and
# neighbouring columns must differ. For a column, the cost of
# choosing digit v is the number of cells in it that are not v.
# Then a simple DP over columns: the state is the digit of the
# current column, and the transition takes the cheapest previous
# digit that differs. Ten digits keep it tiny.

from typing import List


class Solution:
    def minimumOperations(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        cost = [[0] * 10 for _ in range(n)]
        for j in range(n):
            cnt = [0] * 10
            for i in range(m):
                cnt[grid[i][j]] += 1
            for v in range(10):
                cost[j][v] = m - cnt[v]
        dp = cost[0][:]
        for j in range(1, n):
            ndp = [0] * 10
            for v in range(10):
                best = min(dp[u] for u in range(10) if u != v)
                ndp[v] = cost[j][v] + best
            dp = ndp
        return min(dp)

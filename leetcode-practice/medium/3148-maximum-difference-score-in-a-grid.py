# LeetCode 3148. Maximum Difference Score in a Grid — Medium
# https://leetcode.com/problems/maximum-difference-score-in-a-grid/
# Submission 2206735171 — Accepted, Python3
#
# My thinking: for each cell as the second element, the best
# first element is the smallest value anywhere above or to its
# left — so keep a prefix-minimum table that at each cell holds
# the minimum of the cell itself and the prefix minima above and
# to the left. The best score ending at this cell is its value
# minus that minimum (when one exists); the overall answer is
# the largest such score. One pass, since moves only go down or
# right.

from typing import List


class Solution:
    def maxScore(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        INF = 10**18
        pref = [[INF] * n for _ in range(m)]
        ans = -INF
        for i in range(m):
            for j in range(n):
                best = INF
                if i > 0:
                    best = min(best, pref[i - 1][j])
                if j > 0:
                    best = min(best, pref[i][j - 1])
                if best < INF:
                    ans = max(ans, grid[i][j] - best)
                cur = grid[i][j]
                if i > 0:
                    cur = min(cur, pref[i - 1][j])
                if j > 0:
                    cur = min(cur, pref[i][j - 1])
                pref[i][j] = cur
        return ans

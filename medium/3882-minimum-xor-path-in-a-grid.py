# LeetCode 3882. Minimum XOR Path in a Grid — Medium
# https://leetcode.com/problems/minimum-xor-path-in-a-grid/
# Submission 2208863098 — Accepted, Python3 (999/999)
#
# My thinking: the cost of a path is the XOR of the cells on
# it, and every grid value is below 1024, so every reachable
# XOR value is also below 1024 — only ten bits ever matter.
# For each cell I keep the whole set of XOR values reachable
# on some path to it: a cell inherits the sets of its top and
# left neighbours, with each value shifted by XOR-ing the
# cell's own value. The sets stay small (at most 1024 values),
# and the answer is simply the smallest value reachable at
# the bottom-right cell. O(m * n * 1024) time in the worst
# case, O(m * n * 1024) space for the sets.
class Solution:
    def minCost(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        dp = [[set() for _ in range(n)] for _ in range(m)]
        dp[0][0].add(grid[0][0])
        for i in range(m):
            for j in range(n):
                if i == 0 and j == 0:
                    continue
                cur = set()
                if i > 0:
                    cur |= {v ^ grid[i][j] for v in dp[i - 1][j]}
                if j > 0:
                    cur |= {v ^ grid[i][j] for v in dp[i][j - 1]}
                dp[i][j] = cur
        return min(dp[m - 1][n - 1])

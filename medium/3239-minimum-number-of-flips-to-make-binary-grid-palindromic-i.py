# LeetCode 3239. Minimum Number of Flips to Make Binary Grid Palindromic I — Medium
# https://leetcode.com/problems/minimum-number-of-flips-to-make-binary-grid-palindromic-i/
# Submission 2206944892 — Accepted, Python3
#
# My thinking: making all rows palindromic and making all columns
# palindromic are two separate jobs — a flip that helps one side
# does not count for the other, since I only need either one.
# For rows, each mirrored pair in a row costs 1 flip when the two
# cells differ; same for columns. The answer is the cheaper of
# the two totals.

from typing import List


class Solution:
    def minFlips(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        rows = 0
        for i in range(m):
            for j in range(n // 2):
                if grid[i][j] != grid[i][n - 1 - j]:
                    rows += 1
        cols = 0
        for j in range(n):
            for i in range(m // 2):
                if grid[i][j] != grid[m - 1 - i][j]:
                    cols += 1
        return min(rows, cols)

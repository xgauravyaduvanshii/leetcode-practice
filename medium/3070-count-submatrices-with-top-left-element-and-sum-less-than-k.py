# LeetCode 3070. Count Submatrices with Top-Left Element and Sum Less Than k — Medium
# https://leetcode.com/problems/count-submatrices-with-top-left-element-and-sum-less-than-k/
# Submission 2206409065 — Accepted, Python3
#
# My thinking: every submatrix here is anchored at the top-left
# corner, so it is fixed by its bottom-right corner (i, j). I sweep
# the rows keeping each column's running sum, and across each row I
# keep the running total — that total is exactly the sum of the
# submatrix ending at (i, j). All values are non-negative, so once
# the total passes k in a row it only grows, and I can stop that
# row early.

from typing import List


class Solution:
    def countSubmatrices(self, grid: List[List[int]], k: int) -> int:
        m, n = len(grid), len(grid[0])
        col_sums = [0] * n
        ans = 0
        for i in range(m):
            row_sum = 0
            for j in range(n):
                col_sums[j] += grid[i][j]
                row_sum += col_sums[j]
                if row_sum <= k:
                    ans += 1
                else:
                    break
        return ans

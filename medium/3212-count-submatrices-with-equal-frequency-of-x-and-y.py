# LeetCode 3212. Count Submatrices With Equal Frequency of X and Y — Medium
# https://leetcode.com/problems/count-submatrices-with-equal-frequency-of-x-and-y/
# Submission 2206770357 — Accepted, Python3
#
# My thinking: the submatrices are anchored at (0, 0), so each
# one is fixed by its bottom-right corner. Keep running
# per-column counts of X and Y and running row totals; the
# prefix rectangle ending at (i, j) has cur_x X's and cur_y
# Y's, and it counts when the two are equal and positive.

from typing import List


class Solution:
    def numberOfSubmatrices(self, grid: List[List[str]]) -> int:
        m = len(grid)
        n = len(grid[0])
        col_x = [0] * n
        col_y = [0] * n
        ans = 0
        for i in range(m):
            cur_x = 0
            cur_y = 0
            row = grid[i]
            for j in range(n):
                if row[j] == 'X':
                    col_x[j] += 1
                elif row[j] == 'Y':
                    col_y[j] += 1
                cur_x += col_x[j]
                cur_y += col_y[j]
                if cur_x == cur_y and cur_x > 0:
                    ans += 1
        return ans

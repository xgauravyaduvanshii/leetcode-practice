# LeetCode 3446. Sort Matrix by Diagonals — Medium
# https://leetcode.com/problems/sort-matrix-by-diagonals/
# Submission 2207391167 — Accepted, Python3

# My thinking:
# A diagonal is fixed by i - j, and each diagonal is independent of
# the others, so handle them one at a time: collect its values, sort
# them, write them back down the same diagonal. Diagonals in the
# bottom-left triangle, including the main diagonal, start at (r, 0)
# and are sorted in non-increasing order; diagonals in the top-right
# triangle start at (0, c) for c >= 1 and are sorted in non-decreasing
# order. Sorting each diagonal in place keeps everything else exactly
# where it was.

from typing import List


class Solution:
    def sortMatrix(self, grid: List[List[int]]) -> List[List[int]]:
        n = len(grid)
        # Bottom-left triangle, main diagonal included: descending.
        for r in range(n):
            vals = []
            i, j = r, 0
            while i < n and j < n:
                vals.append(grid[i][j])
                i += 1
                j += 1
            vals.sort(reverse=True)
            i, j = r, 0
            for v in vals:
                grid[i][j] = v
                i += 1
                j += 1
        # Top-right triangle: ascending.
        for c in range(1, n):
            vals = []
            i, j = 0, c
            while i < n and j < n:
                vals.append(grid[i][j])
                i += 1
                j += 1
            vals.sort()
            i, j = 0, c
            for v in vals:
                grid[i][j] = v
                i += 1
                j += 1
        return grid

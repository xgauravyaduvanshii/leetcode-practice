# LeetCode 3195. Find the Minimum Area to Cover All Ones I — Medium
# https://leetcode.com/problems/find-the-minimum-area-to-cover-all-ones-i/
# Submission 2206762155 — Accepted, Python3
#
# My thinking: the smallest rectangle covering every 1 is
# fixed by the extreme rows and columns that contain a 1 — the
# topmost, bottommost, leftmost and rightmost 1. Scan the grid
# once for those four bounds; the area is
# (max_row - min_row + 1) * (max_col - min_col + 1).

from typing import List


class Solution:
    def minimumArea(self, grid: List[List[int]]) -> int:
        min_row, max_row = len(grid), -1
        min_col, max_col = len(grid[0]), -1
        for i, row in enumerate(grid):
            for j, val in enumerate(row):
                if val == 1:
                    if i < min_row:
                        min_row = i
                    if i > max_row:
                        max_row = i
                    if j < min_col:
                        min_col = j
                    if j > max_col:
                        max_col = j
        return (max_row - min_row + 1) * (max_col - min_col + 1)

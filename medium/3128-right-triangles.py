# LeetCode 3128. Right Triangles — Medium
# https://leetcode.com/problems/right-triangles/
# Submission 2206712551 — Accepted, Python3
#
# My thinking: a right triangle with legs parallel to the axes
# has its right angle at a 1-cell, one leg going along its row
# and the other down its column. At a 1-cell with r other ones
# in its row and c other ones in its column, there are r * c such
# triangles. Count the ones per row and per column once, then
# add (row - 1) * (col - 1) for every 1-cell.

from typing import List


class Solution:
    def numberOfRightTriangles(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        rows = [sum(r) for r in grid]
        cols = [sum(grid[i][j] for i in range(m)) for j in range(n)]
        ans = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    ans += (rows[i] - 1) * (cols[j] - 1)
        return ans

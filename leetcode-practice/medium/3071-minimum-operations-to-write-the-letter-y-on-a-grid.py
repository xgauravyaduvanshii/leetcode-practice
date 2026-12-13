# LeetCode 3071. Minimum Operations to Write the Letter Y on a Grid — Medium
# https://leetcode.com/problems/minimum-operations-to-write-the-letter-y-on-a-grid/
# Submission 2206411541 — Accepted, Python3
#
# My thinking: the Y cells are the two top diagonals down to the
# centre plus the vertical line from the centre to the bottom, and
# every other cell is a non-Y cell. Once I pick the value for the Y
# cells and a different value for the rest, the cost is just the
# cells in each group that do not already hold that value. There are
# only 3 x 2 such pairs, so I count the values in each group and try
# them all.

from typing import List


class Solution:
    def minimumOperations(self, grid: List[List[int]]) -> int:
        n = len(grid)
        mid = n // 2
        is_y = [[False] * n for _ in range(n)]
        for i in range(mid + 1):
            is_y[i][i] = True
            is_y[i][n - 1 - i] = True
        for i in range(mid + 1, n):
            is_y[i][mid] = True
        cnt_y = [0, 0, 0]
        cnt_n = [0, 0, 0]
        y_total = 0
        for r in range(n):
            for c in range(n):
                if is_y[r][c]:
                    cnt_y[grid[r][c]] += 1
                    y_total += 1
                else:
                    cnt_n[grid[r][c]] += 1
        n_total = n * n - y_total
        return min(
            (y_total - cnt_y[a]) + (n_total - cnt_n[b])
            for a in range(3)
            for b in range(3)
            if a != b
        )

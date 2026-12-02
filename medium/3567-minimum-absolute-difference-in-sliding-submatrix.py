# LeetCode 3567. Minimum Absolute Difference in Sliding Submatrix — Medium
# https://leetcode.com/problems/minimum-absolute-difference-in-sliding-submatrix/
# Submission 2207817220 — Accepted, Python3 (723/723)
#
# My thinking: a k x k window holds at most 900 values and
# there are at most 900 windows, so I just look at each window
# directly. The smallest difference between two distinct values
# is always between neighbours once the distinct values are
# sorted, so I sort the distinct values and scan adjacent pairs;
# a window with fewer than two distinct values scores 0.
from typing import List


class Solution:
    def minAbsDiff(self, grid: List[List[int]], k: int) -> List[List[int]]:
        m = len(grid)
        n = len(grid[0])
        ans = []
        for i in range(m - k + 1):
            row = []
            for j in range(n - k + 1):
                values = sorted({grid[r][c] for r in range(i, i + k) for c in range(j, j + k)})
                diffs = [b - a for a, b in zip(values, values[1:])]
                row.append(min(diffs) if diffs else 0)
            ans.append(row)
        return ans

# LeetCode 3546. Equal Sum Grid Partition I — Medium
# https://leetcode.com/problems/equal-sum-grid-partition-i/
# Submission 2207702613 — Accepted, Python3 (686/686)
#
# My thinking: the two sections must each hold half the total, so
# the total has to be even and the cut has to sit where a running
# sum first reaches exactly half of it. I scan the row sums from
# the top, stopping before the last row so both sections stay
# non-empty, and then do the same down the column sums from the
# left. Either scan hitting the target means a valid cut exists.
from typing import List


class Solution:
    def canPartitionGrid(self, grid: List[List[int]]) -> bool:
        total = sum(map(sum, grid))
        if total % 2:
            return False
        target = total // 2
        running = 0
        for row in grid[:-1]:
            running += sum(row)
            if running == target:
                return True
        cols = [0] * len(grid[0])
        for row in grid:
            for j, v in enumerate(row):
                cols[j] += v
        running = 0
        for j in range(len(cols) - 1):
            running += cols[j]
            if running == target:
                return True
        return False

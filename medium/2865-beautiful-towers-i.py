# LeetCode 2865. Beautiful Towers I — Medium
# https://leetcode.com/problems/beautiful-towers-i/
# Submission 2205453891 — Accepted, Python3
#
# My thinking: pick the peak tower, then heights can only stay
# the same or fall as I move away from it on either side. So for
# a peak at i, each side contributes a running minimum starting
# from heights[i]. I try every position as the peak and keep the
# largest total — n is at most 1000, so trying all peaks is fast
# enough.
from typing import List


class Solution:
    def maximumSumOfHeights(self, heights: List[int]) -> int:
        n = len(heights)
        best = 0
        for i in range(n):
            total = heights[i]
            cur = heights[i]
            for j in range(i - 1, -1, -1):
                cur = min(cur, heights[j])
                total += cur
            cur = heights[i]
            for j in range(i + 1, n):
                cur = min(cur, heights[j])
                total += cur
            best = max(best, total)
        return best

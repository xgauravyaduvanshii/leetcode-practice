# LeetCode 3572. Maximize Y-Sum by Picking a Triplet of Distinct X-Values — Medium
# https://leetcode.com/problems/maximize-ysum-by-picking-a-triplet-of-distinct-xvalues/
# Submission 2207825332 — Accepted, Python3 (729/729)
#
# My thinking: only one index per x-value can appear in the
# triplet, and for a fixed x-value the best choice is always its
# largest y — any smaller y with the same x is useless. So I keep
# just the largest y for each distinct x, and the answer is the sum
# of the three largest of those. Fewer than three distinct x-values
# means no triplet exists, so I return -1.
from typing import List


class Solution:
    def maxSumDistinctTriplet(self, x: List[int], y: List[int]) -> int:
        best = {}
        for xi, yi in zip(x, y):
            if yi > best.get(xi, -1):
                best[xi] = yi
        if len(best) < 3:
            return -1
        top = sorted(best.values(), reverse=True)
        return top[0] + top[1] + top[2]

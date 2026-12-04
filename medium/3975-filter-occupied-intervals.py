# LeetCode 3975. Filter Occupied Intervals — Medium
# https://leetcode.com/problems/filter-occupied-intervals/
# Submission 2209117328 — Accepted, Python3
#
# My thinking: first I sort the occupied intervals and merge any that
# overlap or touch (a start at most one past the previous end joins
# it, since the intervals cover whole integer days). Then each merged
# interval either misses the free window entirely and stays as it is,
# or I cut the free window out of it: I keep the part before freeStart
# and the part after freeEnd, whichever of those exist.
from typing import List


class Solution:
    def filterOccupiedIntervals(self, occupiedIntervals: List[List[int]], freeStart: int, freeEnd: int) -> List[List[int]]:
        occupiedIntervals.sort()
        merged = []
        for s, e in occupiedIntervals:
            if merged and s <= merged[-1][1] + 1:
                merged[-1][1] = max(merged[-1][1], e)
            else:
                merged.append([s, e])
        ans = []
        for s, e in merged:
            if e < freeStart or s > freeEnd:
                ans.append([s, e])
            else:
                if s < freeStart:
                    ans.append([s, freeStart - 1])
                if e > freeEnd:
                    ans.append([freeEnd + 1, e])
        return ans

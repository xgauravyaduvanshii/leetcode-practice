# LeetCode 3761. Minimum Absolute Distance Between Mirror Pairs — Medium
# https://leetcode.com/problems/minimum-absolute-distance-between-mirror-pairs/
# Submission 2208419371 — Accepted, Python3 (742/742)
#
# My thinking: a pair (i, j) is a mirror pair exactly when the
# number at j equals the digit-reversal of the number at i. So I
# walk left to right remembering, for each value seen, the latest
# index where its reversal appeared; whenever the current value
# was seen as a reversal before, that gives a mirror pair, and
# keeping only the latest index is enough because the closest
# pair for this value uses the nearest earlier match. No match
# at all means -1.
from typing import List


class Solution:
    def minMirrorPairDistance(self, nums: List[int]) -> int:
        last = {}
        answer = float('inf')
        for i, x in enumerate(nums):
            if x in last:
                answer = min(answer, i - last[x])
            last[int(str(x)[::-1])] = i
        return -1 if answer == float('inf') else answer

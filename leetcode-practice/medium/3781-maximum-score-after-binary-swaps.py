# LeetCode 3781. Maximum Score After Binary Swaps — Medium
# https://leetcode.com/problems/maximum-score-after-binary-swaps/
# Submission 2208533091 — Accepted, Python3 (865/865)
#
# My thinking: a '1' can only slide left past '0's, never right, so
# after any swaps the 1s occupy some positions no further right than
# their original ones. Scanning left to right, each position i is
# reachable by a 1 exactly when at least one 1 has appeared at or
# before i — and the best score puts the largest available number
# under each such 1. I keep a max-heap of the numbers seen so far;
# whenever s[i] is '1', I pop the largest and add it to the score.
from typing import List


class Solution:
    def maximumScore(self, nums: List[int], s: str) -> int:
        import heapq
        heap = []
        ans = 0
        for x, ch in zip(nums, s):
            heapq.heappush(heap, -x)
            if ch == '1':
                ans += -heapq.heappop(heap)
        return ans

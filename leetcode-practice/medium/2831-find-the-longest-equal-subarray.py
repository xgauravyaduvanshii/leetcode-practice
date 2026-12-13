# LeetCode 2831. Find the Longest Equal Subarray — Medium
# https://leetcode.com/problems/find-the-longest-equal-subarray/
# Submission 2205340544 — Accepted, Python3
#
# My thinking: for each value, look at its occurrence
# positions in order. Any chosen set of occurrences spans
# from its first to its last position, and the elements
# between them that must be deleted are exactly the span
# length minus the number of chosen occurrences. Slide a
# window over the positions, shrinking while the deletions
# exceed k, and keep the largest window size.
from collections import defaultdict


class Solution:
    def longestEqualSubarray(self, nums: list[int], k: int) -> int:
        pos = defaultdict(list)
        for i, v in enumerate(nums):
            pos[v].append(i)
        ans = 0
        for p in pos.values():
            left = 0
            for right in range(len(p)):
                while (p[right] - p[left] + 1) - (right - left + 1) > k:
                    left += 1
                ans = max(ans, right - left + 1)
        return ans

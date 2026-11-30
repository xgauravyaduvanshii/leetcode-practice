# LeetCode 3034. Number of Subarrays That Match a Pattern I — Medium
# https://leetcode.com/problems/number-of-subarrays-that-match-a-pattern-i/
# Submission 2206384935 — Accepted, Python3
#
# My thinking: only the up/down/flat steps between neighbours matter,
# so I turn nums into a sign array (+1 when the next number is
# bigger, -1 when smaller, 0 when equal) and count how many times
# the pattern appears as a contiguous run inside it. With n at most
# 100 a direct scan is plenty.

from typing import List


class Solution:
    def countMatchingSubarrays(self, nums: List[int], pattern: List[int]) -> int:
        n, m = len(nums), len(pattern)
        diffs = [(nums[i + 1] > nums[i]) - (nums[i + 1] < nums[i]) for i in range(n - 1)]
        return sum(1 for i in range(n - m) if diffs[i : i + m] == pattern)

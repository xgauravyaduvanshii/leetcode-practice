# LeetCode 3255. Find the Power of K-Size Subarrays II — Medium
# https://leetcode.com/problems/find-the-power-of-k-size-subarrays-ii/
# Submission 2206960415 — Accepted, Python3

# My thinking:
# The only thing that matters about a window is how long the current run of
# steps that rise by exactly one is. I walk once through the array keeping
# that run length: it grows by one when nums[i] == nums[i - 1] + 1 and resets
# to 1 otherwise. Once I have seen k elements, the window ending at i is
# good exactly when the run is at least k long, and then its power is nums[i]
# itself (the largest element, since the run is ascending); otherwise -1.
# That is a single O(n) pass, which is what the bigger limits here need.

from typing import List


class Solution:
    def resultsArray(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        ans = []
        run = 1
        for i in range(n):
            if i > 0:
                run = run + 1 if nums[i] == nums[i - 1] + 1 else 1
            if i >= k - 1:
                ans.append(nums[i] if run >= k else -1)
        return ans

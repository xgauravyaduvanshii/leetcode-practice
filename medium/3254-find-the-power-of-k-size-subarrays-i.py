# LeetCode 3254. Find the Power of K-Size Subarrays I — Medium
# https://leetcode.com/problems/find-the-power-of-k-size-subarrays-i/
# Submission 2206958822 — Accepted, Python3

# My thinking:
# A window is good only when every step inside it goes up by exactly one,
# so I just check each window of size k directly: if nums[j + 1] == nums[j] + 1
# for every j in the window, its power is its last (largest) element,
# otherwise -1. n is at most 500, so the O(n * k) scan is plenty fast.

from typing import List


class Solution:
    def resultsArray(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        ans = []
        for i in range(n - k + 1):
            good = True
            for j in range(i, i + k - 1):
                if nums[j + 1] != nums[j] + 1:
                    good = False
                    break
            ans.append(nums[i + k - 1] if good else -1)
        return ans

# LeetCode 3350. Adjacent Increasing Subarrays Detection II — Medium
# https://leetcode.com/problems/adjacent-increasing-subarrays-detection-ii/
# Submission 2207132346 — Accepted, Python3
#
# My thinking:
# For each split between two neighbours, the two adjacent subarrays of
# length k have to sit on either side of it: the left one ends at the
# split and the right one starts at it. So I precompute, for every index,
# how long the strictly increasing run ending there is, and how long the
# strictly increasing run starting there is. At a split the best k is
# just the smaller of the two runs, and the answer is the largest of
# those over all splits. A single element always counts, so the answer
# is at least 1.

from typing import List


class Solution:
    def maxIncreasingSubarrays(self, nums: List[int]) -> int:
        n = len(nums)
        up = [1] * n
        for i in range(1, n):
            if nums[i] > nums[i - 1]:
                up[i] = up[i - 1] + 1
        down = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] < nums[i + 1]:
                down[i] = down[i + 1] + 1
        ans = 0
        for i in range(1, n):
            ans = max(ans, min(up[i - 1], down[i]))
        return ans

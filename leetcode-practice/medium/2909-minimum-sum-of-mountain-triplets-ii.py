# LeetCode 2909. Minimum Sum of Mountain Triplets II — Medium
# https://leetcode.com/problems/minimum-sum-of-mountain-triplets-ii/
# Submission 2206003472 — Accepted, Python3
#
# My thinking: for the peak j, the cheapest left foot is the
# smallest value before j and the cheapest right foot is the
# smallest value after j — any other choice only costs more. So I
# precompute prefix minimums and suffix minimums, try every j as
# the peak, and keep the smallest sum where both feet are strictly
# lower than the peak. No such j means -1.
from typing import List


class Solution:
    def minimumSum(self, nums: List[int]) -> int:
        n = len(nums)
        prefix_min = [0] * n
        prefix_min[0] = nums[0]
        for i in range(1, n):
            prefix_min[i] = min(prefix_min[i - 1], nums[i])
        suffix_min = [0] * n
        suffix_min[n - 1] = nums[n - 1]
        for i in range(n - 2, -1, -1):
            suffix_min[i] = min(suffix_min[i + 1], nums[i])
        ans = float('inf')
        for j in range(1, n - 1):
            if prefix_min[j - 1] < nums[j] and suffix_min[j + 1] < nums[j]:
                ans = min(ans, prefix_min[j - 1] + nums[j] + suffix_min[j + 1])
        return -1 if ans == float('inf') else ans

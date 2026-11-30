# LeetCode 3196. Maximize Total Cost of Alternating Subarrays — Medium
# https://leetcode.com/problems/maximize-total-cost-of-alternating-subarrays/
# Submission 2206762927 — Accepted, Python3
#
# My thinking: split the array into subarrays; each subarray
# contributes its elements with alternating signs starting with
# +. For the element at i, either it starts a new subarray
# (added with +) or continues the previous one (added with -,
# but only if the previous element was added with + — a
# continuation after a - would just be a new subarray).
# dp0 = best total with nums[i] added, dp1 = best total with
# nums[i] subtracted; transition: dp0' = max(dp0, dp1) + x,
# dp1' = dp0 - x. Two running values are enough.

from typing import List


class Solution:
    def maximumTotalCost(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        dp0 = nums[0] + nums[1]
        dp1 = nums[0] - nums[1]
        for i in range(2, n):
            ndp0 = max(dp0, dp1) + nums[i]
            ndp1 = dp0 - nums[i]
            dp0, dp1 = ndp0, ndp1
        return max(dp0, dp1)

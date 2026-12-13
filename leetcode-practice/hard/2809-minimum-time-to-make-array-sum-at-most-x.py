# LeetCode 2809. Minimum Time to Make Array Sum At Most x — Hard
# https://leetcode.com/problems/minimum-time-to-make-array-sum-at-most-x/
# Submission 2211242358 — Accepted, Python3
#
# My thinking: I sort the pairs by their growth rate
# and use a knapsack DP, where dp[j] is the cheapest
# total I can remove by zeroing j elements. The first
# time t where the remaining sum after t seconds fits
# under x is the answer; if no t fits, it is -1.

from typing import List


class Solution:
    def minimumTime(self, nums1: List[int], nums2: List[int], x: int) -> int:
        n = len(nums1)
        pairs = sorted(zip(nums2, nums1))
        INF = 10 ** 18
        dp = [INF] * (n + 1)
        dp[0] = 0
        for b, a in pairs:
            for j in range(n, 0, -1):
                if dp[j - 1] != INF:
                    dp[j] = min(dp[j], dp[j - 1] + a + b * j)
        total = sum(nums1)
        for t in range(n + 1):
            if dp[t] == INF:
                continue
            if total + sum(nums2) * t - dp[t] <= x:
                return t
        return -1

# LeetCode 2919. Minimum Increment Operations to Make Array Beautiful — Medium
# https://leetcode.com/problems/minimum-increment-operations-to-make-array-beautiful/
# Submission 2206019824 — Accepted, Python3
#
# My thinking: beautiful means every three consecutive elements
# contain one that is at least k. Raising element i costs
# max(0, k - nums[i]). dp[i] is the cheapest way to make the
# prefix up to i beautiful with i raised — it is cost[i] plus the
# cheapest of the three previous dp values, since the last raised
# element before i can be at most three back. The answer is the
# cheapest of the last three dp values, as the tail needs no raise
# past the final window.
from typing import List


class Solution:
    def minIncrementOperations(self, nums: List[int], k: int) -> int:
        n = len(nums)
        cost = [max(0, k - x) for x in nums]
        dp = [0] * n
        dp[0] = cost[0]
        dp[1] = cost[1]
        dp[2] = cost[2]
        for i in range(3, n):
            dp[i] = cost[i] + min(dp[i - 1], dp[i - 2], dp[i - 3])
        return min(dp[n - 1], dp[n - 2], dp[n - 3])

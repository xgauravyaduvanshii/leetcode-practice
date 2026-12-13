# LeetCode 3840. House Robber V — Medium
# https://leetcode.com/problems/house-robber-v/
# Submission 2208708450 — Accepted, Python3 (1014/1014)
#
# My thinking: this is the classic house-robber DP with one twist —
# neighbours may both be robbed, but only when their colours differ.
# Let dp[i] be the best haul using houses 0..i. Either I skip house i
# (then the answer is dp[i-1]) or I take it: if its colour differs
# from house i-1, the best haul before it is dp[i-1] itself, since
# taking i-1 as well is allowed; if the colours match, I must skip
# i-1 and fall back to dp[i-2]. So dp[i] is the max of skipping i and
# taking i with the right predecessor. Only the last two dp values
# matter, so two variables are enough and the whole thing is O(n).
from typing import List


class Solution:
    def rob(self, nums: List[int], colors: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        dp_prev2 = 0        # dp[i-2]
        dp_prev1 = nums[0]  # dp[0]
        for i in range(1, n):
            if colors[i] != colors[i - 1]:
                take = nums[i] + dp_prev1
            else:
                take = nums[i] + dp_prev2
            cur = dp_prev1 if dp_prev1 > take else take
            dp_prev2, dp_prev1 = dp_prev1, cur
        return dp_prev1

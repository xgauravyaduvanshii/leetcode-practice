# LeetCode 2915. Length of the Longest Subsequence That Sums to Target — Medium
# https://leetcode.com/problems/length-of-the-longest-subsequence-that-sums-to-target/
# Submission 2206014890 — Accepted, Python3
#
# My thinking: this is a 0/1 knapsack where the value of an item is
# 1 — I only care how many numbers I can pack. dp[s] is the longest
# subsequence summing to s; I walk the sums backwards for each
# number so it is used at most once, and dp[target] is the answer,
# or -1 when no subsequence reaches it.
from typing import List


class Solution:
    def lengthOfLongestSubsequence(self, nums: List[int], target: int) -> int:
        dp = [-10 ** 9] * (target + 1)
        dp[0] = 0
        for num in nums:
            for s in range(target, num - 1, -1):
                if dp[s - num] >= 0:
                    dp[s] = max(dp[s], dp[s - num] + 1)
        return dp[target] if dp[target] >= 0 else -1

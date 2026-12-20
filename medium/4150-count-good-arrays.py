# LeetCode 4150. Count Good Arrays — Medium
# https://leetcode.com/problems/count-good-arrays/
# Submission 2220994348 — Accepted, Python3
#
# My thinking: values are at most 100, so I keep a DP over
# the value chosen at the current position. The next value
# can stay the same or move by one, so each new count is the
# sum of the previous counts for value-1, value and value+1,
# keeping only values up to that position's limit.


class Solution:
    def countGoodArrays(self, nums: list[int]) -> int:
        MOD = 10**9 + 7
        dp = [0] * 103
        for v in range(1, nums[0] + 1):
            dp[v] = 1
        for cap in nums[1:]:
            s = [a + b + c for a, b, c in zip(dp, dp[1:], dp[2:])]
            ndp = [0] * 103
            for v in range(1, cap + 1):
                ndp[v] = s[v - 1] % MOD
            dp = ndp
        return sum(dp) % MOD

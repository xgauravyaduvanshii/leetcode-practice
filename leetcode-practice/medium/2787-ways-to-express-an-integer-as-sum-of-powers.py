# LeetCode 2787. Ways to Express an Integer as Sum of Powers — Medium
# https://leetcode.com/problems/ways-to-express-an-integer-as-sum-of-powers/
# Submission 2205285627 — Accepted, Python3
#
# My thinking: this is counting subsets of the powers
# 1^x, 2^x, 3^x, ... that sum to n, each usable once. A
# 0/1 knapsack DP over the powers, iterating the target
# downwards so each power is used at most once, counts them
# modulo 1e9+7.
class Solution:
    def numberOfWays(self, n: int, x: int) -> int:
        MOD = 10 ** 9 + 7
        dp = [0] * (n + 1)
        dp[0] = 1
        b = 1
        while True:
            p = b ** x
            if p > n:
                break
            for s in range(n, p - 1, -1):
                dp[s] = (dp[s] + dp[s - p]) % MOD
            b += 1
        return dp[n]

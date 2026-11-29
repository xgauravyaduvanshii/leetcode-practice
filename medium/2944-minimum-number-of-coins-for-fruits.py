# LeetCode 2944. Minimum Number of Coins for Fruits — Medium
# https://leetcode.com/problems/minimum-number-of-coins-for-fruits/
# Submission 2206049905 — Accepted, Python3
#
# My thinking: buying fruit i (1-indexed) pays its price and makes
# the next i fruits free, so the next fruit I ever have to pay for
# is somewhere from i + 1 to 2i + 1. Working backwards, dp[i] is
# the price of fruit i plus the cheapest dp[j] over that range, and
# dp[1] is the answer. (The statement's reward wording is confusing;
# the range [i+1, 2i+1] is what the examples and the official hint
# pin down.)
from typing import List


class Solution:
    def minimumCoins(self, prices: List[int]) -> int:
        n = len(prices)
        INF = float('inf')
        dp = [0] * (n + 2)
        for i in range(n, 0, -1):
            best = INF
            for j in range(i + 1, min(2 * i + 1, n + 1) + 1):
                best = min(best, dp[j])
            dp[i] = prices[i - 1] + best
        return dp[1]

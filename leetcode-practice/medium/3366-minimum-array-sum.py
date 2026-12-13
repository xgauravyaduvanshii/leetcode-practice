# LeetCode 3366. Minimum Array Sum — Medium
# https://leetcode.com/problems/minimum-array-sum/
# Submission 2207248943 — Accepted, Python3

# My thinking:
# Each element is handled on its own — the two operations are each
# used at most once per element — so the only thing that carries
# between elements is how many of each operation I have spent. I keep
# a table dp[a][b], the smallest sum so far after spending a of
# operation 1 and b of operation 2, and for each new element I try all
# five choices: leave it, halve it (rounding up), subtract k if it is
# big enough, or do both — in both orders, because halving first and
# subtracting first can land on different values. The best entry over
# the whole table at the end is the answer.

from typing import List


class Solution:
    def minArraySum(self, nums: List[int], k: int, op1: int, op2: int) -> int:
        INF = float("inf")
        dp = [[INF] * (op2 + 1) for _ in range(op1 + 1)]
        dp[0][0] = 0
        for x in nums:
            ndp = [[INF] * (op2 + 1) for _ in range(op1 + 1)]
            for a in range(op1 + 1):
                for b in range(op2 + 1):
                    cur = dp[a][b]
                    if cur == INF:
                        continue
                    # Leave it alone.
                    ndp[a][b] = min(ndp[a][b], cur + x)
                    # Operation 1 only: halve, rounding up.
                    if a < op1:
                        ndp[a + 1][b] = min(ndp[a + 1][b], cur + (x + 1) // 2)
                    # Operation 2 only: subtract k, needs x >= k.
                    if b < op2 and x >= k:
                        ndp[a][b + 1] = min(ndp[a][b + 1], cur + x - k)
                    if a < op1 and b < op2:
                        # Both, operation 2 first then operation 1.
                        if x >= k:
                            ndp[a + 1][b + 1] = min(
                                ndp[a + 1][b + 1], cur + (x - k + 1) // 2
                            )
                        # Both, operation 1 first then operation 2.
                        if (x + 1) // 2 >= k:
                            ndp[a + 1][b + 1] = min(
                                ndp[a + 1][b + 1], cur + (x + 1) // 2 - k
                            )
            dp = ndp
        return min(min(row) for row in dp)

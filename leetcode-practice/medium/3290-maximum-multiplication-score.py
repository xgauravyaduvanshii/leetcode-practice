# LeetCode 3290. Maximum Multiplication Score — Medium
# https://leetcode.com/problems/maximum-multiplication-score/
# Submission 2206978870 — Accepted, Python3

# My thinking:
# I walk through b once and keep, for each prefix of a, the best score
# achievable so far. For each value x in b I try using it as the pick
# for a[j] — the score becomes the best score for a[j-1] plus a[j]*x —
# scanning j from 3 down to 0 so a value is never reused for two picks
# in the same step. Four numbers, one pass, and dp[3] is the answer.

from typing import List


class Solution:
    def maxScore(self, a: List[int], b: List[int]) -> int:
        NEG = float("-inf")
        dp = [NEG] * 4
        for x in b:
            for j in range(3, -1, -1):
                prev = 0 if j == 0 else dp[j - 1]
                if prev != NEG:
                    dp[j] = max(dp[j], prev + a[j] * x)
        return dp[3]

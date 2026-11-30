# LeetCode 3180. Maximum Total Reward Using Operations I — Medium
# https://leetcode.com/problems/maximum-total-reward-using-operations-i/
# Submission 2206755287 — Accepted, Python3
#
# My thinking: sort the distinct values. An operation adds a
# value v to the total only if the current total is below v, so
# the reachable totals form a subset-sum problem with the extra
# rule that v can only extend totals smaller than v. A boolean
# DP over totals, scanning v upward and extending only totals
# s < v, captures exactly the reachable totals; the largest
# reachable total is the answer.

from typing import List


class Solution:
    def maxTotalReward(self, rewardValues: List[int]) -> int:
        vals = sorted(set(rewardValues))
        total = sum(vals)
        dp = [False] * (total + 1)
        dp[0] = True
        for v in vals:
            for s in range(v - 1, -1, -1):
                if dp[s]:
                    dp[s + v] = True
        for s in range(total, -1, -1):
            if dp[s]:
                return s
        return 0

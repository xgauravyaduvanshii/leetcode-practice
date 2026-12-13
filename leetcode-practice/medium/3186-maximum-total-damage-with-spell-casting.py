# LeetCode 3186. Maximum Total Damage With Spell Casting — Medium
# https://leetcode.com/problems/maximum-total-damage-with-spell-casting/
# Submission 2206757649 — Accepted, Python3
#
# My thinking: group equal powers — casting power v deals
# v * (its count) and forbids any other power within 2 of v.
# Sort the distinct powers; dp[i] is the best damage using the
# first i powers. For power v, either skip it (dp[i]) or take
# it together with the best over all powers below v - 2
# (dp[j], where j is the first index with value >= v - 2) —
# that keeps every taken pair more than 2 apart, which is
# exactly the constraint.

from collections import Counter
from typing import List


class Solution:
    def maximumTotalDamage(self, power: List[int]) -> int:
        items = sorted(Counter(power).items())
        vals = [v for v, _ in items]
        dp = [0] * (len(items) + 1)
        j = 0
        for i, (v, c) in enumerate(items):
            while vals[j] < v - 2:
                j += 1
            dp[i + 1] = max(dp[i], dp[j] + v * c)
        return dp[-1]

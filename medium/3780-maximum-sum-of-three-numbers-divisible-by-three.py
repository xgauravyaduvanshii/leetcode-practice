# LeetCode 3780. Maximum Sum of Three Numbers Divisible by Three — Medium
# https://leetcode.com/problems/maximum-sum-of-three-numbers-divisible-by-three/
# Submission 2208530287 — Accepted, Python3 (1037/1037)
#
# My thinking: a sum of three numbers is divisible by 3 exactly when
# their remainders mod 3 are either all equal (0+0+0, 1+1+1, 2+2+2)
# or one of each (0+1+2). So I group the numbers by remainder and keep
# the biggest ones in each group. The best same-remainder triplet is
# the three largest of that group; the best mixed triplet is the
# largest of each group. I take the max of the candidates that exist,
# and 0 if none do.
from typing import List


class Solution:
    def maximumSum(self, nums: List[int]) -> int:
        groups = [[], [], []]
        for x in nums:
            groups[x % 3].append(x)
        for g in groups:
            g.sort(reverse=True)
        ans = 0
        for r in range(3):
            if len(groups[r]) >= 3:
                ans = max(ans, sum(groups[r][:3]))
        if groups[0] and groups[1] and groups[2]:
            ans = max(ans, groups[0][0] + groups[1][0] + groups[2][0])
        return ans

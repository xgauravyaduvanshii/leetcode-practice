# LeetCode 3576. Transform Array to All Equal Elements — Medium
# https://leetcode.com/problems/transform-array-to-all-equal-elements/
# Submission 2207829786 — Accepted, Python3 (607/607)
#
# My thinking: I try both targets, 1 and -1. Flipping the pair
# (i, i+1) is the only operation that can still change position i
# once I have swept past i-1, so the choice is forced: whenever
# nums[i] is not the target, I must flip (i, i+1). After the sweep
# the last element decides — if it matches the target and I used at
# most k flips, that target works. Using fewer than k flips is
# fine, since flipping one index twice cancels out.
from typing import List


class Solution:
    def canMakeEqual(self, nums: List[int], k: int) -> bool:
        for target in (1, -1):
            a = list(nums)
            ops = 0
            for i in range(len(a) - 1):
                if a[i] != target:
                    a[i] = -a[i]
                    a[i + 1] = -a[i + 1]
                    ops += 1
            if a[-1] == target and ops <= k:
                return True
        return False

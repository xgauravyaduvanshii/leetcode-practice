# LeetCode 2871. Split Array Into Maximum Number of Subarrays — Medium
# https://leetcode.com/problems/split-array-into-maximum-number-of-subarrays/
# Submission 2205950219 — Accepted, Python3
#
# My thinking: AND-ing a subarray can only clear bits, never set
# them, so a part has AND 0 exactly when every bit is cleared
# somewhere inside it. If the AND of the whole array is not 0,
# some bit survives everywhere and no split works — the answer is
# 1. Otherwise I walk left to right, AND-ing as I go, and cut the
# moment the running AND hits 0: that cut is the shortest possible
# first part, so it leaves the most room for more parts, and
# repeating the same greedy choice is optimal.
from typing import List


class Solution:
    def maxSubarrays(self, nums: List[int]) -> int:
        total = nums[0]
        for x in nums:
            total &= x
        if total != 0:
            return 1
        ans = 0
        cur = -1
        for x in nums:
            cur &= x
            if cur == 0:
                ans += 1
                cur = -1
        return ans

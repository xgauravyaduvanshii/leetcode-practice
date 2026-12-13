# LeetCode 3952. Maximum Total Value of Covered Indices — Medium
# https://leetcode.com/problems/maximum-total-value-of-covered-indices/
# Submission 2208921544 — Accepted, Python3 (999/999 testcases)
#
# My thinking: each token moves left by at most one place and only
# once, so tokens from different blocks of consecutive '1's can never
# reach each other — every block is independent. Inside one block
# [l, r] there are exactly as many tokens as positions, and each
# token either stays or steps one place left, so the block can cover
# any r - l + 1 of the r - l + 2 positions from l - 1 to r — all of
# them except one. To maximise the value I cover all of them except
# the cheapest index, so the block contributes the sum of nums over
# [l - 1, r] minus its minimum. When a block starts at 0 there is no
# position to its left, so it simply covers all of [0, r]. I add up
# the contributions of all the blocks.
from typing import List


class Solution:
    def maxTotal(self, nums: List[int], s: str) -> int:
        n = len(nums)
        total = 0
        i = 0
        while i < n:
            if s[i] == "0":
                i += 1
                continue
            # [l, r] is one maximal block of consecutive tokens.
            l = i
            while i < n and s[i] == "1":
                i += 1
            r = i - 1
            if l == 0:
                total += sum(nums[0 : r + 1])
            else:
                block = nums[l - 1 : r + 1]
                total += sum(block) - min(block)
        return total

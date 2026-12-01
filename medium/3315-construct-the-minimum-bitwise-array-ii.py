# LeetCode 3315. Construct the Minimum Bitwise Array II — Medium
# https://leetcode.com/problems/construct-the-minimum-bitwise-array-ii/
# Submission 2207101959 — Accepted, Python3

# My thinking:
# Adding 1 to ans flips its trailing ones to zero and its lowest zero
# bit to one, so ans | (ans + 1) is just ans with its lowest zero bit
# set. That means num must be ans with one bit cleared: the cleared bit
# k has to be 1 in num, and every bit below k in num has to be 1 too
# (so that k really is the lowest zero bit of ans). To make ans as
# small as possible I clear the highest such bit, which is one below
# the run of trailing ones in num; if num is even it has no trailing
# ones at all and the answer is -1.

from typing import List


class Solution:
    def minBitwiseArray(self, nums: List[int]) -> List[int]:
        ans = []
        for num in nums:
            trailing_ones = 0
            x = num
            while x & 1:
                trailing_ones += 1
                x >>= 1
            if trailing_ones == 0:
                ans.append(-1)
            else:
                ans.append(num - (1 << (trailing_ones - 1)))
        return ans

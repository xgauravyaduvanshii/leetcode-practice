# LeetCode 3153. Sum of Digit Differences of All Pairs — Medium
# https://leetcode.com/problems/sum-of-digit-differences-of-all-pairs/
# Submission 2206741270 — Accepted, Python3
#
# My thinking: process the numbers left to right, keeping per
# position how many times each digit has appeared. When the
# current number shows digit d at a position, every earlier
# number with a different digit there contributes one to the
# answer — that is i minus the count of d seen so far. Summing
# over positions counts every differing pair exactly once.

from typing import List


class Solution:
    def sumDigitDifferences(self, nums: List[int]) -> int:
        ans = 0
        strs = [str(x) for x in nums]
        m = len(strs[0])
        counts = [[0] * 10 for _ in range(m)]
        for i, s in enumerate(strs):
            for j, ch in enumerate(s):
                d = ord(ch) - 48
                ans += i - counts[j][d]
                counts[j][d] += 1
        return ans

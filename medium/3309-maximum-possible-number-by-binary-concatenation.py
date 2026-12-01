# LeetCode 3309. Maximum Possible Number by Binary Concatenation — Medium
# https://leetcode.com/problems/maximum-possible-number-by-binary-concatenation/
# Submission 2207096430 — Accepted, Python3

# My thinking:
# There are only three numbers, so I try all six orders, join their
# binary writings, read the result as a binary number, and keep the
# largest — the best order is the one whose concatenation reads biggest.

from itertools import permutations
from typing import List


class Solution:
    def maxGoodNumber(self, nums: List[int]) -> int:
        best = 0
        for perm in permutations(nums):
            text = "".join(bin(x)[2:] for x in perm)
            best = max(best, int(text, 2))
        return best

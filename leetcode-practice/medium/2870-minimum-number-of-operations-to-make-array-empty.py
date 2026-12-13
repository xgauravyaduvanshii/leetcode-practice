# LeetCode 2870. Minimum Number of Operations to Make Array Empty — Medium
# https://leetcode.com/problems/minimum-number-of-operations-to-make-array-empty/
# Submission 2205946300 — Accepted, Python3
#
# My thinking: each operation deletes two or three copies of one
# value, so values never mix — I just count how many times each
# number appears. A value that appears once can never be deleted,
# so the answer is -1. Any other count f needs ceil(f / 3)
# operations: threes, with one pair swapped in when the remainder
# is 1 (for example 4 = 2 + 2) — and (f + 2) // 3 already gives
# exactly that.
from collections import Counter
from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        ops = 0
        for f in Counter(nums).values():
            if f == 1:
                return -1
            ops += (f + 2) // 3
        return ops

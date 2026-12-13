# LeetCode 3011. Find if Array Can Be Sorted — Medium
# https://leetcode.com/problems/find-if-array-can-be-sorted/
# Submission 2206304356 — Accepted, Python3
#
# My thinking: only adjacent swaps are allowed, and two neighbours
# can only swap when they have the same number of set bits. That
# splits the array into blocks of equal popcount that can never
# exchange elements, so each block can only be sorted within
# itself. I sort every block and check whether the whole array
# comes out sorted.

from typing import List


class Solution:
    def canSortArray(self, nums: List[int]) -> bool:
        from itertools import groupby
        segs = [sorted(g) for _, g in groupby(nums, key=lambda v: bin(v).count('1'))]
        flat = [v for seg in segs for v in seg]
        return flat == sorted(nums)

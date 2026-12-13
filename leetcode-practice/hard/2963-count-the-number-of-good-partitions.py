# LeetCode 2963. Count the Number of Good Partitions — Hard
# https://leetcode.com/problems/count-the-number-of-good-partitions/
# Submission 2211388739 — Accepted, Python3
#
# My thinking: a cut can only go where no value crosses it.
# I scan once, tracking the last occurrence of each number;
# every time the scan reaches the furthest last occurrence
# seen so far, a forced segment ends. With s segments there
# are s-1 free cut positions, so 2^(s-1) good partitions.

from typing import List


class Solution:
    def numberOfGoodPartitions(self, nums: List[int]) -> int:
        MOD = 10 ** 9 + 7
        last = {}
        for i, num in enumerate(nums):
            last[num] = i
        segments = 0
        end = 0
        for i, num in enumerate(nums):
            end = max(end, last[num])
            if i == end:
                segments += 1
        return pow(2, segments - 1, MOD)

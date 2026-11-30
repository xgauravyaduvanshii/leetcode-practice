# LeetCode 2997. Minimum Number of Operations to Make Array XOR Equal to K — Medium
# https://leetcode.com/problems/minimum-number-of-operations-to-make-array-xor-equal-to-k/
# Submission 2206272016 — Accepted, Python3
#
# My thinking: flipping one bit of one number flips exactly one
# bit of the array's total XOR, so the number of operations I need
# is just the number of bit positions where the current XOR of the
# whole array differs from k. I XOR all the numbers together, XOR
# with k, and count the set bits.

from typing import List


class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        return bin(__import__('functools').reduce(lambda a, b: a ^ b, nums, 0) ^ k).count('1')

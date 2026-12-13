# LeetCode 3191. Minimum Operations to Make Binary Array Elements Equal to One I — Medium
# https://leetcode.com/problems/minimum-operations-to-make-binary-array-elements-equal-to-one-i/
# Submission 2206758485 — Accepted, Python3
#
# My thinking: an operation flips three consecutive elements,
# and the leftmost element can only be fixed by the operation
# starting at its own position — so sweep left to right and
# flip whenever the current element is 0. That choice is
# forced, hence optimal. After the sweep the last two elements
# can no longer be changed: if either is 0, the task is
# impossible (-1).

from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        a = nums[:]
        ops = 0
        for i in range(len(a) - 2):
            if a[i] == 0:
                ops += 1
                a[i] ^= 1
                a[i + 1] ^= 1
                a[i + 2] ^= 1
        return ops if all(v == 1 for v in a) else -1

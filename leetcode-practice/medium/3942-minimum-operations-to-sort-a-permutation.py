# LeetCode 3942. Minimum Operations to Sort a Permutation — Medium
# https://leetcode.com/problems/minimum-operations-to-sort-a-permutation/
# Submission 2208918991 — Accepted, Python3 (1001/1001 testcases)
#
# My thinking: rotating left and reversing the whole array are the
# only moves, so the sorted array is only reachable from two families
# of starting arrays. First, rotations of the increasing order: if 0
# sits at index i, rotating left i times sorts the array, and the
# reverse-rotate-reverse detour (reverse, rotate left n - i times,
# reverse) does the same thing in 2 + (n - i) moves, so I take the
# smaller of the two. Second, rotations of the decreasing order: if
# n - 1 sits at index j, rotating left j times and then reversing
# sorts the array in j + 1 moves, and reversing first and then
# rotating left n - j times also sorts it in 1 + (n - j) moves, so I
# take the smaller of the two. If the array belongs to neither family
# it can never be sorted, so I return -1.
from typing import List


class Solution:
    def minOperations(self, nums: List[int]) -> int:
        n = len(nums)
        answer = None

        # Family 1: nums is a rotation of [0, 1, ..., n - 1].
        i = nums.index(0)
        if all(nums[(i + t) % n] == t for t in range(n)):
            answer = min(i, 2 + (n - i) % n)

        # Family 2: nums is a rotation of [n - 1, ..., 1, 0].
        j = nums.index(n - 1)
        if all(nums[(j + t) % n] == n - 1 - t for t in range(n)):
            cost = min(1 + j, 1 + (n - j) % n)
            answer = cost if answer is None else min(answer, cost)

        return -1 if answer is None else answer

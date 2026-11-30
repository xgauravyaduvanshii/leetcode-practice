# LeetCode 3152. Special Array II — Medium
# https://leetcode.com/problems/special-array-ii/
# Submission 2206736595 — Accepted, Python3
#
# My thinking: a subarray is special when no two neighbours
# share a parity. Mark every "bad" boundary between adjacent
# elements with the same parity, then a prefix sum over those
# marks answers each query in O(1): the subarray [l, r] is
# special exactly when it contains no bad boundary.

from typing import List


class Solution:
    def isArraySpecial(
        self, nums: List[int], queries: List[List[int]]
    ) -> List[bool]:
        n = len(nums)
        pref = [0] * n
        for i in range(1, n):
            pref[i] = pref[i - 1] + (
                1 if (nums[i] % 2) == (nums[i - 1] % 2) else 0
            )
        return [pref[r] - pref[l] == 0 for l, r in queries]

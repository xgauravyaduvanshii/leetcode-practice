# LeetCode 4099. Minimum Operations to Sort With Locked Indices — Medium
# https://leetcode.com/problems/minimum-operations-to-sort-with-locked-indices/
# Submission 2209481204 — Accepted, Python3
#
# My thinking: sorting by adjacent swaps always takes exactly the
# inversion count of swaps. A locked index only matters if something
# must cross it: it can stay locked exactly when it already holds its
# final value i+1 and every value before it is at most i+1 (so nothing
# needs to cross it either way). Every other locked index must be
# unlocked once. If more such indices exist than k allows, sorting is
# impossible; otherwise the answer is inversions + the number of
# required unlocks.
class Solution:
    def minOperations(self, nums: list[int], locked: list[int], k: int) -> int:
        n = len(nums)
        bit = [0] * (n + 2)
        def bit_add(i, delta):
            while i <= n:
                bit[i] += delta
                i += i & -i
        def bit_sum(i):
            s = 0
            while i > 0:
                s += bit[i]
                i -= i & -i
            return s
        inversions = 0
        for idx, x in enumerate(nums):
            inversions += idx - bit_sum(x)
            bit_add(x, 1)
        required = 0
        pref_max = 0
        for i, x in enumerate(nums):
            pref_max = max(pref_max, x)
            if locked[i] == 1 and not (x == i + 1 and pref_max == i + 1):
                required += 1
        if required > k:
            return -1
        return inversions + required

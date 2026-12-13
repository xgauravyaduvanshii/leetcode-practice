# LeetCode 3551. Minimum Swaps to Sort by Digit Sum — Medium
# https://leetcode.com/problems/minimum-swaps-to-sort-by-digit-sum/
# Submission 2207704298 — Accepted, Python3 (807/807)
#
# My thinking: sorting is by digit sum first and by the number
# itself on ties, and the numbers are distinct, so the target
# order is fully fixed. The minimum number of swaps to reach it
# is a cycle count: each element belongs at one known position,
# and a cycle of length L can be fixed in L - 1 swaps. I build
# the value-to-target-position map, walk each unvisited cycle,
# and add length - 1 for every cycle.
from typing import List


def digit_sum(x: int) -> int:
    s = 0
    while x:
        s += x % 10
        x //= 10
    return s


class Solution:
    def minSwaps(self, nums: List[int]) -> int:
        ordered = sorted(nums, key=lambda x: (digit_sum(x), x))
        pos = {v: i for i, v in enumerate(ordered)}
        seen = [False] * len(nums)
        swaps = 0
        for i in range(len(nums)):
            if seen[i] or pos[nums[i]] == i:
                continue
            j = i
            length = 0
            while not seen[j]:
                seen[j] = True
                j = pos[nums[j]]
                length += 1
            swaps += length - 1
        return swaps

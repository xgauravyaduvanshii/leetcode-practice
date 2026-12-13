# LeetCode 4134. K-Step Array Simulation — Easy
# https://leetcode.com/problems/k-step-array-simulation/
# Submission 2210563589 — Accepted, Python3 (1000/1000 testcases)
#
# My thinking: one step updates every element at the same time, using the
# values from before the step. An element grows by 1 when it is bigger
# than its left neighbour, and shrinks by 1 when it is less than or equal
# to its right neighbour; an element with no neighbour on a side simply
# skips that side's rule. Both rules can apply to the same element in one
# step, so I build the whole next array from the old one with a list
# comprehension and repeat that k times.
class Solution:
    def simulateArray(self, nums: list[int], k: int) -> list[int]:
        n = len(nums)
        for _ in range(k): nums = [x + (1 if i > 0 and x > nums[i - 1] else 0) - (1 if i < n - 1 and x <= nums[i + 1] else 0) for i, x in enumerate(nums)]
        return nums

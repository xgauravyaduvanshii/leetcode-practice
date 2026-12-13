# LeetCode 2971. Find Polygon With the Largest Perimeter — Medium
# https://leetcode.com/problems/find-polygon-with-the-largest-perimeter/
# Submission 2206242430 — Accepted, Python3
#
# My thinking: after sorting, any polygon's sides are some prefix
# of the sorted array ending at its longest side, and it is a valid
# polygon exactly when the sum of all the shorter sides is bigger
# than that longest side. I walk the sorted array keeping a running
# prefix sum, and every time the prefix beats the current side I
# record a new best perimeter; the last one recorded is the largest,
# since the sides only grow.

from typing import List


class Solution:
    def largestPerimeter(self, nums: List[int]) -> int:
        nums.sort()
        prefix = 0
        ans = -1
        for i, x in enumerate(nums):
            if i >= 2 and prefix > x:
                ans = prefix + x
            prefix += x
        return ans

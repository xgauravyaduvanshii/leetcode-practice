# LeetCode 2918. Minimum Equal Sum of Two Arrays After Replacing Zeros — Medium
# https://leetcode.com/problems/minimum-equal-sum-of-two-arrays-after-replacing-zeros/
# Submission 2206017744 — Accepted, Python3
#
# My thinking: a zero must become at least 1, so each array's
# smallest possible sum is its sum plus its zero count. The two
# arrays have to reach the same total, so the answer is the larger
# of the two minimums — unless the array with no zeros is stuck
# below the other array's minimum, in which case it is impossible.
from typing import List


class Solution:
    def minSum(self, nums1: List[int], nums2: List[int]) -> int:
        sum1 = sum(nums1)
        zeros1 = nums1.count(0)
        sum2 = sum(nums2)
        zeros2 = nums2.count(0)
        min1 = sum1 + zeros1
        min2 = sum2 + zeros2
        if zeros1 == 0 and min2 > sum1:
            return -1
        if zeros2 == 0 and min1 > sum2:
            return -1
        return max(min1, min2)

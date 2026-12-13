# LeetCode 2905. Find Indices With Index and Value Difference II — Medium
# https://leetcode.com/problems/find-indices-with-index-and-value-difference-ii/
# Submission 2205997155 — Accepted, Python3
#
# My thinking: for the right index i, the left index j only has to
# satisfy j <= i - indexDifference, so I keep the smallest and the
# largest value seen so far among the allowed j's. If either one
# differs from nums[i] by at least valueDifference, that pair is
# the answer — the extremes are the only candidates that can ever
# work.
from typing import List


class Solution:
    def findIndices(self, nums: List[int], indexDifference: int, valueDifference: int) -> List[int]:
        n = len(nums)
        min_idx = 0
        max_idx = 0
        for i in range(indexDifference, n):
            j = i - indexDifference
            if nums[j] < nums[min_idx]:
                min_idx = j
            if nums[j] > nums[max_idx]:
                max_idx = j
            if abs(nums[i] - nums[min_idx]) >= valueDifference:
                return [min_idx, i]
            if abs(nums[i] - nums[max_idx]) >= valueDifference:
                return [max_idx, i]
        return [-1, -1]

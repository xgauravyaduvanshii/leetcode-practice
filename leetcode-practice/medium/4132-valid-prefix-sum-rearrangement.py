# LeetCode 4132. Valid Prefix Sum Rearrangement — Medium
# https://leetcode.com/problems/valid-prefix-sum-rearrangement/
# Submission 2210403505 — Accepted, Python3 (774/774 testcases)
#
# My thinking: if the whole array already sums to k there is no valid
# rearrangement. Otherwise I sort ascending and look for the first
# prefix that sums to k. If none exists the sorted order already works.
# If one exists I swap that element with the last element so the
# running total changes at that point; when the two are equal I swap
# the first element with the last instead, and if even that cannot
# change anything the answer is impossible.
from typing import List


class Solution:
    def rearrangeArray(self, nums: List[int], k: int) -> List[int]:
        if sum(nums) == k:
            return []
        nums.sort()
        s = 0
        idx = -1
        for i, x in enumerate(nums):
            s += x
            if s == k:
                idx = i
                break
        if idx == -1:
            return nums
        if nums[idx] != nums[-1]:
            nums[idx], nums[-1] = nums[-1], nums[idx]
            return nums
        if nums[0] == nums[idx]:
            return []
        nums[0], nums[-1] = nums[-1], nums[0]
        return nums

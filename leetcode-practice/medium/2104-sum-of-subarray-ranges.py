# LeetCode 2104. Sum of Subarray Ranges — Medium
# https://leetcode.com/problems/sum-of-subarray-ranges/
# Submission 2211405591 — Accepted, Python3
#
# My thinking: for each start I extend the end while
# tracking the running min and max — the range of every
# subarray is simply max minus min.

from typing import List


class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)
        total = 0
        for i in range(n):
            cur_min = cur_max = nums[i]
            for j in range(i, n):
                cur_min = min(cur_min, nums[j])
                cur_max = max(cur_max, nums[j])
                total += cur_max - cur_min
        return total

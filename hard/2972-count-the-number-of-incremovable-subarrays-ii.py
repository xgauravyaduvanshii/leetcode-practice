# LeetCode 2972. Count the Number of Incremovable Subarrays II — Hard
# https://leetcode.com/problems/count-the-number-of-incremovable-subarrays-ii/
# Submission 2211392084 — Accepted, Python3
#
# My thinking: the answer is fixed by the longest strictly
# increasing prefix and suffix. For each possible left part
# I binary-search the earliest suffix position that keeps
# the join strictly increasing and count the valid right ends.

from bisect import bisect_right
from typing import List


class Solution:
    def incremovableSubarrayCount(self, nums: List[int]) -> int:
        n = len(nums)
        prefix_end = 0
        while prefix_end + 1 < n and nums[prefix_end] < nums[prefix_end + 1]:
            prefix_end += 1
        if prefix_end == n - 1:
            return n * (n + 1) // 2
        suffix_start = n - 1
        while suffix_start - 1 >= 0 and nums[suffix_start - 1] < nums[suffix_start]:
            suffix_start -= 1
        count = 0
        for i in range(prefix_end + 2):
            left = max(suffix_start, i + 1)
            if i == 0:
                count += n - left + 1
            else:
                pos = bisect_right(nums, nums[i - 1], left, n)
                count += n - pos + 1
        return count

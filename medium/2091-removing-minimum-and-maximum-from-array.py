# LeetCode 2091. Removing Minimum and Maximum From Array — Medium
# https://leetcode.com/problems/removing-minimum-and-maximum-from-array/
# Submission 2211402693 — Accepted, Python3
#
# My thinking: the min and max positions split the array.
# Deleting from the left only, the right only, or both ends
# are the three options — I take the cheapest of the three.

from typing import List


class Solution:
    def minimumDeletions(self, nums: List[int]) -> int:
        n = len(nums)
        min_index = nums.index(min(nums))
        max_index = nums.index(max(nums))
        left = min(min_index, max_index)
        right = max(min_index, max_index)
        return min(right + 1, n - left, left + 1 + n - right)

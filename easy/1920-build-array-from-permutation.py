# LeetCode 1920. Build Array from Permutation — Easy
# https://leetcode.com/problems/build-array-from-permutation/
# Submission 2211426214 — Accepted, Python3
#
# My thinking: the answer at each position i is simply
# nums[nums[i]] — a direct list comprehension.

from typing import List


class Solution:
    def buildArray(self, nums: List[int]) -> List[int]:
        return [nums[num] for num in nums]
